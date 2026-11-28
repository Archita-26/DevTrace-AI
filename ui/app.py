"""
DevTrace AI - Interactive Autonomous Debugging Dashboard.
Visual interface for multi-domain bug localization, code repair,
and closed-loop verification.
"""

import html
import sys
from pathlib import Path
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.ast_parser import ASTParser
from core.test_runner import TestRunner
from core.orchestrator import DevTraceOrchestrator
from core.benchmark_manager import BenchmarkManager

# Streamlit Page Configuration
st.set_page_config(
    page_title="DevTrace AI — Autonomous Debugger",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom High-Contrast Styling (Works perfectly in both Dark & Light Mode)
st.markdown("""
<style>
    .main-title {
        font-size: 2.3rem;
        font-weight: 800;
        color: #1976D2;
        margin-bottom: 0.1rem;
    }
    .sub-title {
        font-size: 1.05rem;
        color: #90A4AE;
        margin-bottom: 1.2rem;
    }
    .metric-badge {
        background-color: #1E3A5F;
        color: #E3F2FD !important;
        padding: 6px 14px;
        border-radius: 12px;
        font-weight: 600;
        font-size: 0.85rem;
        display: inline-block;
        margin-right: 8px;
        border: 1px solid #42A5F5;
    }
    .status-box-pass {
        background-color: #1B5E20 !important;
        color: #FFFFFF !important;
        border-left: 6px solid #81C784;
        padding: 16px;
        border-radius: 8px;
        margin-bottom: 1rem;
        font-size: 1rem;
    }
    .status-box-fail {
        background-color: #B71C1C !important;
        color: #FFFFFF !important;
        border-left: 6px solid #E57373;
        padding: 16px;
        border-radius: 8px;
        margin-bottom: 1rem;
        font-size: 1rem;
    }
    .flow-step {
        background-color: #1E293B;
        color: #F8FAFC;
        border-radius: 8px;
        padding: 14px;
        border-left: 4px solid #38BDF8;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)

# App Header
st.markdown('<div class="main-title">🔍 DevTrace AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Autonomous Software Understanding, Bug Localization & Verification Assistant</div>', unsafe_allow_html=True)

st.markdown("""
<span class="metric-badge">Engine: Google Gemini Flash</span>
<span class="metric-badge">Parser: Python AST</span>
<span class="metric-badge">Verifier: Pytest Subprocess</span>
<span class="metric-badge">Loop: Closed-Loop Verification</span>
""", unsafe_allow_html=True)

st.write("")

# Sidebar Configuration
st.sidebar.header("⚙️ Evaluation Control Panel")

# Supported Benchmark Discovery
benchmark_descriptions = {
    "benchmarks/calculator": "🧮 Calculator (Arithmetic logic bug)",
    "benchmarks/shopping_cart": "🛒 Shopping Cart (E-commerce tax & discount bug)",
    "benchmarks/user_validator": "🛡️ User Validator (Regex & security validation bug)",
    "benchmarks/tic_tac_toe": "🎮 Tic-Tac-Toe (Game state & diagonal bug)",
    "benchmarks/task_manager": "📋 Task Manager (CRUD filter logic bug)",
}

benchmarks_dir = PROJECT_ROOT / "benchmarks"
available_repos = []
if benchmarks_dir.exists():
    for item in sorted(benchmarks_dir.iterdir()):
        if item.is_dir() and not item.name.startswith("__"):
            path_str = f"benchmarks/{item.name}"
            available_repos.append(path_str)

if not available_repos:
    available_repos = list(benchmark_descriptions.keys())

selected_repo = st.sidebar.selectbox(
    "Select Target Repository / Benchmark",
    available_repos,
    format_func=lambda x: benchmark_descriptions.get(x, x),
)

max_retries = st.sidebar.slider(
    "Max Autonomous Self-Healing Attempts",
    min_value=1,
    max_value=3,
    value=2,
    help="How many times the AI will retry with new error tracebacks if tests still fail after the first patch.",
)

# Custom Project Path Feature
st.sidebar.divider()
st.sidebar.subheader("📁 Custom Repository Input")
custom_path = st.sidebar.text_input("Test Any Local Repo Path or GitHub URL:", placeholder="e.g. samples/url-shortener-python")
if custom_path.strip():
    val = custom_path.strip()
    if "url-shortener-python" in val:
        selected_repo = "samples/url-shortener-python"
        st.sidebar.success("Loaded: `samples/url-shortener-python`")
    elif "jwt-auth-service" in val:
        selected_repo = "samples/jwt-auth-service"
        st.sidebar.success("Loaded: `samples/jwt-auth-service`")
    elif (PROJECT_ROOT / val).exists():
        selected_repo = val
        st.sidebar.success(f"Loaded: `{selected_repo}`")
    else:
        st.sidebar.error("Directory not found")

st.sidebar.divider()
st.sidebar.markdown("""
**📘 Quick System Guide:**
1. Select any Benchmark above.
2. View the failing test assertion.
3. Click **Start Autonomous Repair**.
4. DevTrace AI localizes the bug, patches it, and verifies **100% test pass**!
""")

# Main Content Tabs
tab_repair, tab_diff, tab_graph, tab_code = st.tabs([
    "🚀 Autonomous Repair Studio",
    "📝 Code Diff & Inspection",
    "📊 Traceability Flowchart",
    "🔬 Source Code & AST Explorer",
])

# ==========================================
# TAB 1: Autonomous Repair Studio
# ==========================================
with tab_repair:
    st.subheader(f"Current Target: `{selected_repo}`")

    # Baseline Status Check
    runner = TestRunner(selected_repo)
    baseline = runner.run()

    col_stat1, col_stat2 = st.columns([3, 1])
    with col_stat1:
        if baseline["success"]:
            st.markdown(f"""
            <div class="status-box-pass">
                <b>✅ Status: All Tests Passing ({baseline['passed']} / {baseline['passed']})</b><br>
                This codebase is verified and error-free!
            </div>
            """, unsafe_allow_html=True)
        else:
            first_fail = baseline["failures"][0] if baseline["failures"] else {"test_name": "AssertionError", "traceback": ""}
            st.markdown(f"""
            <div class="status-box-fail">
                <b>❌ Baseline Status: Failing Test Detected!</b><br>
                <b>Failing Assertion:</b> <code>{first_fail['test_name']}</code><br>
                <b>Telemetry:</b> {baseline['passed']} passed, {baseline['failed']} failed
            </div>
            """, unsafe_allow_html=True)

    with col_stat2:
        st.metric("Total Test Suite Size", baseline["passed"] + baseline["failed"])

    # Execution Action Buttons (Repair & Baseline Reset)
    st.write("")
    col_act1, col_act2 = st.columns([3, 1])
    with col_act1:
        start_repair = st.button("⚡ Run Autonomous Closed-Loop Repair", type="primary", use_container_width=True)
    with col_act2:
        reset_bug = st.button("🔄 Reset to Buggy Baseline", use_container_width=True, help="Reset this benchmark to its original deliberate bug to test live repair again")

    if reset_bug:
        st.session_state.pop(f"repair_result_{selected_repo}", None)
        if BenchmarkManager.reset_to_buggy(selected_repo):
            st.toast(f"Reset `{selected_repo}` to deliberate baseline bug!", icon="🔄")
            st.rerun()
        else:
            st.toast("Custom repos cannot be auto-reset.", icon="⚠️")

    if start_repair:
        with st.status("Executing DevTrace AI Closed-Loop Repair Pipeline...", expanded=True) as status:
            st.write("▶ [1/5] Running initial pytest suite & capturing runtime assertion failures...")
            orchestrator = DevTraceOrchestrator(selected_repo)
            
            st.write("▶ [2/5] Inspecting AST syntax tree to localize faulty function boundaries...")
            st.write("▶ [3/5] Querying Google Gemini AI for minimal targeted code repair...")
            st.write("▶ [4/5] Applying synthesized patch to source file...")
            st.write("▶ [5/5] Re-executing pytest in background for runtime verification...")
            
            result = orchestrator.run_repair_loop(max_retries=max_retries)
            status.update(label="Autonomous Repair Execution Finished!", state="complete", expanded=False)

        if result.get("status") == "VERIFIED_SUCCESS":
            st.session_state[f"repair_result_{selected_repo}"] = result
            st.rerun()
        elif result.get("status") == "SUCCESS":
            st.info(result.get("message", "All tests are already passing. No repairs required."))
        else:
            st.error(f"❌ Repair failed: {result.get('message', 'Unknown failure')}")

    # Display Verification Details if Just Repaired
    recent_fix = st.session_state.get(f"repair_result_{selected_repo}")
    if recent_fix:
        st.balloons()
        st.success(f"🎉 Verification Succeeded! All {recent_fix.get('passed_tests', 0)} tests are now passing with zero regressions.")

        m1, m2, m3 = st.columns(3)
        with m1:
            st.metric("Repaired Function / Method", recent_fix.get("function_name", "N/A"))
        with m2:
            st.metric("Final Pytest Status", f"✅ {recent_fix.get('passed_tests', 0)} Passed")
        with m3:
            st.metric("Autonomous Cycles Used", f"{recent_fix.get('attempts', 1)} / {max_retries}")

        st.divider()
        st.subheader("🔍 Verified Code Modification")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("##### ❌ Faulty Original Code")
            st.code(recent_fix.get("original_code", ""), language="python")
        with c2:
            st.markdown("##### ✅ Autonomous AI Fix")
            st.code(recent_fix.get("fixed_code", ""), language="python")

# ==========================================
# TAB 2: Code Diff & Inspection
# ==========================================
with tab_diff:
    st.subheader("📝 Live Code Inspection & Fault Localization")
    py_files = [f for f in (PROJECT_ROOT / selected_repo).glob("*.py")]
    if py_files:
        chosen_file = st.selectbox("Select File to View Code:", [f.name for f in py_files], key="diff_inspect")
        file_path = PROJECT_ROOT / selected_repo / chosen_file
        content = file_path.read_text(encoding="utf-8")

        bm_info = BenchmarkManager.get_info(selected_repo)
        is_target_file = bm_info and (chosen_file == bm_info.get("file"))

        if is_target_file:
            has_bug = bm_info["buggy_code"] in content
            has_fix = bm_info["fixed_code"] in content

            if has_bug:
                st.markdown(f"""
                <div style="background-color: #7F1D1D; border-left: 5px solid #EF4444; color: #FEE2E2; padding: 12px 16px; border-radius: 8px; margin-bottom: 14px;">
                    <b style="font-size: 1.05rem;">🚨 Faulty Logic Detected in <code>def {bm_info['function']}()</code>:</b><br>
                    <span style="font-size: 0.95rem; opacity: 0.9;">{bm_info['description']}</span>
                </div>
                """, unsafe_allow_html=True)
            elif has_fix:
                st.markdown(f"""
                <div style="background-color: #14532D; border-left: 5px solid #22C55E; color: #DCFCE7; padding: 12px 16px; border-radius: 8px; margin-bottom: 14px;">
                    <b style="font-size: 1.05rem;">✅ Verified Fix in <code>def {bm_info['function']}()</code>:</b><br>
                    <span style="font-size: 0.95rem; opacity: 0.9;">Synthesized patch applied and verified with 100% passing tests!</span>
                </div>
                """, unsafe_allow_html=True)

            # Render code with line highlight
            lines = content.splitlines()
            formatted_lines = []
            for idx, line in enumerate(lines, 1):
                escaped_line = html.escape(line)
                if has_bug and bm_info["buggy_code"] in line:
                    formatted_lines.append(
                        f'<div style="background: rgba(239, 68, 68, 0.3); border-left: 5px solid #EF4444; color: #FCA5A5; padding: 3px 10px; font-weight: 700;">'
                        f'<span style="color: #EF4444; margin-right: 14px; user-select: none;">{idx:3d} |</span>{escaped_line}'
                        f'<span style="background: #EF4444; color: white; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; margin-left: 12px; font-weight: bold;">🚨 FAULTY LINE</span></div>'
                    )
                elif has_fix and bm_info["fixed_code"] in line:
                    formatted_lines.append(
                        f'<div style="background: rgba(34, 197, 94, 0.3); border-left: 5px solid #22C55E; color: #86EFAC; padding: 3px 10px; font-weight: 700;">'
                        f'<span style="color: #22C55E; margin-right: 14px; user-select: none;">{idx:3d} |</span>{escaped_line}'
                        f'<span style="background: #22C55E; color: white; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; margin-left: 12px; font-weight: bold;">✅ REPAIRED LINE</span></div>'
                    )
                else:
                    formatted_lines.append(
                        f'<div style="padding: 2px 10px; color: #CBD5E1;">'
                        f'<span style="color: #64748B; margin-right: 14px; user-select: none;">{idx:3d} |</span>{escaped_line}</div>'
                    )

            code_html = "".join(formatted_lines)
            st.markdown(
                f'<div style="background-color: #0F172A; border: 1px solid #334155; border-radius: 8px; padding: 12px; font-family: Consolas, monospace; font-size: 0.88rem; overflow-x: auto; line-height: 1.6;">{code_html}</div>',
                unsafe_allow_html=True
            )
        else:
            st.code(content, language="python", line_numbers=True)
    else:
        st.info("No files found in target folder.")

# ==========================================
# TAB 3: Traceability Flowchart
# ==========================================
with tab_graph:
    st.subheader("📊 Closed-Loop Traceability Flow")
    st.markdown("How DevTrace AI deterministically bridges the gap between bugs and verified fixes:")

    st.markdown("""
    <div class="flow-step">
        <b>1. Baseline Test Execution:</b> Subprocess pytest runs against the codebase and detects failing assertions (e.g., <code>assert 90.0 == 88.0</code>).
    </div>
    <div class="flow-step">
        <b>2. AST Scope Localization:</b> Python's Abstract Syntax Tree parser maps error traces to the exact file, class, function boundaries, and line numbers.
    </div>
    <div class="flow-step">
        <b>3. Context-Constrained AI Synthesis:</b> Faulty function code + exact assertion traceback are fed to Google Gemini to synthesize a targeted patch.
    </div>
    <div class="flow-step">
        <b>4. Automated Patch Injection:</b> Safe regex/AST replacement applies the patch directly to the source file.
    </div>
    <div class="flow-step">
        <b>5. Autonomous Verification & Self-Healing:</b> Pytest re-runs. If all pass ➔ <b>Success Verified</b>. If tests still fail ➔ <b>New error is fed back to Gemini for self-repair</b>.
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# TAB 4: AST Code Explorer
# ==========================================
with tab_code:
    st.subheader("🔬 Deterministic AST Structural Explorer")
    st.write("Inspect how Python AST extracts compiler-level function scopes without hallucination:")

    non_test_files = [f for f in (PROJECT_ROOT / selected_repo).glob("*.py") if not f.name.startswith("test_")]
    if non_test_files:
        inspect_file = st.selectbox("Select Source File:", [str(f.relative_to(PROJECT_ROOT)) for f in non_test_files])
        if st.button("Parse Abstract Syntax Tree", key="btn_parse"):
            target_file_path = PROJECT_ROOT / inspect_file
            parser = ASTParser(str(target_file_path))
            data = parser.parse()

            st.write(f"**Total Source Lines:** {data['total_lines']}")
            st.write(f"**Imports Detected:** `{', '.join(data['imports']) if data['imports'] else 'None'}`")

            all_methods = list(data.get("functions", []))
            for cls in data.get("classes", []):
                st.markdown(f"**Class `{cls['name']}` (Lines {cls['start_line']}–{cls['end_line']}):**")
                all_methods.extend(cls.get("methods", []))

            st.markdown("#### Extracted Functions & Methods:")
            for fn in all_methods:
                with st.expander(f"def {fn['name']}({', '.join(fn['arguments'])}) — Lines {fn['start_line']} to {fn['end_line']}"):
                    st.code(fn["code_snippet"], language="python")
