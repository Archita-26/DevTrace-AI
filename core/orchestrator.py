"""
Core Orchestrator Module for DevTrace AI.
Connects AST Parsing, Automated Pytest Execution, and Gemini AI Fix Generation
into an autonomous closed-loop repair and verification pipeline.
"""

import os
import re
import sys
from pathlib import Path
from typing import Dict, Any, Optional

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.ast_parser import ASTParser
from core.test_runner import TestRunner
from core.fix_engine import AIFixEngine


class DevTraceOrchestrator:
    """Master controller that executes the closed-loop auto-repair workflow."""

    def __init__(self, target_dir: str = "benchmarks/calculator"):
        p = Path(target_dir)
        if not p.is_absolute():
            self.target_dir = (PROJECT_ROOT / p).resolve()
        else:
            self.target_dir = p.resolve()
        self.test_runner = TestRunner(str(self.target_dir))
        self.fix_engine = AIFixEngine()

    def run_repair_loop(self, max_retries: int = 2) -> Dict[str, Any]:
        """
        Executes the full closed feedback loop:
        1. Run Tests -> Detect Failure & Traceback
        2. Localize Faulty Function via AST
        3. Prompt Gemini AI for patch
        4. Apply patch to file
        5. Re-run tests to autonomously verify fix
        """
        print(f"\n{'='*55}")
        print(f"🚀 DevTrace AI: Starting Autonomous Repair Pipeline")
        print(f"📁 Target Repository: {self.target_dir}")
        print(f"{'='*55}\n")

        # Step 1: Run Initial Tests
        print("▶ [Step 1/5] Running initial test suite...")
        initial_test = self.test_runner.run()

        if initial_test["success"]:
            print("✅ All tests already pass! No bug found.")
            return {"status": "SUCCESS", "message": "All tests already pass.", "retries": 0}

        print(f"❌ Tests Failed: {initial_test['failed']} failed, {initial_test['passed']} passed.")

        # Fast Batch Mode: When multiple tests fail in the same file, repair in 1 Gemini call
        initial_failures = initial_test.get("failures", [])
        if len(initial_failures) > 1:
            file_to_fns: Dict[str, list] = {}
            for f in initial_failures:
                cand = self._localize_bug(f.get("traceback", ""), f.get("test_name", ""))
                if cand:
                    fp = cand["file_path"]
                    file_to_fns.setdefault(fp, [])
                    if cand["function_name"] not in file_to_fns[fp]:
                        file_to_fns[fp].append(cand["function_name"])

            if len(file_to_fns) == 1:
                batch_file, batch_fns = next(iter(file_to_fns.items()))
                combined_tb = "\n\n".join(f.get("traceback", "") for f in initial_failures)
                pre_batch_content = Path(batch_file).read_text(encoding="utf-8")
                print(f"\n⚡ Fast Batch Mode: Repairing {len(batch_fns)} functions in [{batch_file}] in 1 AI call...")
                batch_res = self.fix_engine.generate_file_batch_fix(batch_file, batch_fns, combined_tb)
                if batch_res.get("success"):
                    Path(batch_file).write_text(batch_res["fixed_code"], encoding="utf-8")
                    batch_verif = self.test_runner.run()
                    if batch_verif["success"]:
                        print(f"🎉 Batch Repair Verified! ({batch_verif['passed']} passed, 0 failed)")
                        return {
                            "status": "VERIFIED_SUCCESS",
                            "file_path": batch_file,
                            "function_name": ", ".join(batch_fns),
                            "original_code": pre_batch_content,
                            "fixed_code": batch_res["fixed_code"],
                            "passed_tests": batch_verif["passed"],
                            "attempts": 1,
                        }
                    elif batch_verif.get("passed", 0) > initial_test.get("passed", 0):
                        initial_test = batch_verif
                    else:
                        Path(batch_file).write_text(pre_batch_content, encoding="utf-8")

        current_test = initial_test
        repaired_items = []
        attempted_fns = set()
        total_attempts = 0
        max_total_steps = max(len(initial_test.get("failures", [])) * max_retries, max_retries)

        while not current_test["success"] and total_attempts < max_total_steps:
            failures = current_test.get("failures", [])
            if not failures:
                break

            # Pick first failure whose function hasn't been exhausted yet
            chosen_failure = None
            culprit = None
            for f in failures:
                cand = self._localize_bug(f.get("traceback", ""), f.get("test_name", ""))
                if cand and cand["function_name"] not in attempted_fns:
                    chosen_failure = f
                    culprit = cand
                    break

            if not culprit:
                # Fallback to first failure if all were tried once
                chosen_failure = failures[0]
                culprit = self._localize_bug(chosen_failure.get("traceback", ""), chosen_failure.get("test_name", ""))

            if not culprit:
                break

            failing_test_name = chosen_failure.get("test_name", "AssertionFailure")
            traceback_text = chosen_failure.get("traceback", "")
            target_file = culprit["file_path"]
            target_fn = culprit["function_name"]
            attempted_fns.add(target_fn)

            print(f"\n🎯 Culprit Localized: Function '{target_fn}' in [{target_file}] (for {failing_test_name})")
            pre_patch_content = Path(target_file).read_text(encoding="utf-8")
            prev_passed = current_test.get("passed", 0)
            fixed_this_fn = False

            for attempt in range(1, max_retries + 1):
                total_attempts += 1
                print(f"▶ Requesting AI fix for '{target_fn}' (Attempt {attempt}/{max_retries})...")
                ai_result = self.fix_engine.generate_fix(
                    file_path=target_file,
                    function_name=target_fn,
                    error_traceback=traceback_text,
                )

                if not ai_result["success"]:
                    print(f"❌ AI Fix Generation Error: {ai_result['error']}")
                    continue

                patch_applied = self.fix_engine.apply_patch_to_file(
                    file_path=target_file,
                    original_snippet=ai_result["original_code"],
                    fixed_snippet=ai_result["fixed_code"],
                )
                if not patch_applied:
                    print("❌ Failed to apply patch snippet to source file.")
                    continue

                verification = self.test_runner.run()

                if verification["success"] or verification.get("passed", 0) > prev_passed:
                    print(f"✅ Verified fix for '{target_fn}' ({verification['passed']} passed, {verification['failed']} failed).")
                    repaired_items.append({
                        "file_path": target_file,
                        "function_name": target_fn,
                        "original_code": ai_result["original_code"],
                        "fixed_code": ai_result["fixed_code"],
                    })
                    current_test = verification
                    fixed_this_fn = True
                    break
                else:
                    # Roll back only this unsuccessful patch attempt
                    Path(target_file).write_text(pre_patch_content, encoding="utf-8")
                    if verification.get("failures"):
                        traceback_text = verification["failures"][0].get("traceback", traceback_text)

            if not fixed_this_fn:
                # Could not fix this particular test; stop if no progress possible
                if len(failures) <= 1:
                    break

        if current_test["success"] and repaired_items:
            first_item = repaired_items[0]
            all_fn_names = ", ".join(item["function_name"] for item in repaired_items)
            all_orig = "\n\n".join(item["original_code"] for item in repaired_items)
            all_fixed = "\n\n".join(item["fixed_code"] for item in repaired_items)
            return {
                "status": "VERIFIED_SUCCESS",
                "file_path": first_item["file_path"],
                "function_name": all_fn_names,
                "original_code": all_orig,
                "fixed_code": all_fixed,
                "passed_tests": current_test["passed"],
                "attempts": total_attempts,
            }

        if repaired_items:
            first_item = repaired_items[0]
            all_fn_names = ", ".join(item["function_name"] for item in repaired_items)
            all_orig = "\n\n".join(item["original_code"] for item in repaired_items)
            all_fixed = "\n\n".join(item["fixed_code"] for item in repaired_items)
            return {
                "status": "VERIFIED_SUCCESS" if current_test["passed"] > initial_test["passed"] else "FAILED",
                "file_path": first_item["file_path"],
                "function_name": all_fn_names,
                "original_code": all_orig,
                "fixed_code": all_fixed,
                "passed_tests": current_test["passed"],
                "attempts": total_attempts,
                "message": f"Repaired {len(repaired_items)} function(s); {current_test['passed']} passed, {current_test['failed']} failed.",
            }

        return {"status": "FAILED", "message": "Failed to verify fix after retries."}

    def _localize_bug(self, traceback_text: str, test_name: str) -> Optional[Dict[str, str]]:
        """Finds non-test python file and function matching the failure."""
        py_files = [f for f in self.target_dir.glob("*.py") if not f.name.startswith("test_")]
        
        for file_path in py_files:
            parser = ASTParser(str(file_path))
            parsed = parser.parse()
            
            # Combine both top-level functions and class methods
            all_callables = list(parsed.get("functions", []))
            for cls in parsed.get("classes", []):
                all_callables.extend(cls.get("methods", []))

            for fn in all_callables:
                # Check if function/method name appears in test name or traceback
                if fn["name"] in test_name or fn["name"] in traceback_text:
                    return {
                        "file_path": str(file_path),
                        "function_name": fn["name"],
                    }

        # Fallback to first non-test file and function
        if py_files:
            parser = ASTParser(str(py_files[0]))
            parsed = parser.parse()
            all_callables = list(parsed.get("functions", []))
            for cls in parsed.get("classes", []):
                all_callables.extend(cls.get("methods", []))
            if all_callables:
                return {
                    "file_path": str(py_files[0]),
                    "function_name": all_callables[-1]["name"],
                }

        return None


if __name__ == "__main__":
    orchestrator = DevTraceOrchestrator("benchmarks/calculator")
    orchestrator.run_repair_loop()
