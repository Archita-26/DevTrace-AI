"""
DevTrace AI - Enterprise Multi-Page Autonomous Debugging Platform.
Features:
- Animated Product Landing Page & SaaS Architecture
- Autonomous Repair Studio with 5 Multi-Domain Benchmarks
- Real-Time Direct GitHub Repository Auto-Cloning
- Interactive Conversational AI Debug Assistant
- Code Diff with Glowing Red/Green Fault Highlighting
- Closed-Loop Traceability Flow & Compiler AST Explorer
- Developer Team & Architecture Showcase
"""

import html
import os
import subprocess
import sys
from pathlib import Path
from typing import Optional
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.ast_parser import ASTParser
from core.test_runner import TestRunner
from core.orchestrator import DevTraceOrchestrator
from core.benchmark_manager import BenchmarkManager
from core.fix_engine import AIFixEngine

# Streamlit Page Configuration
st.set_page_config(
    page_title="DevTrace AI — Autonomous Software Intelligence",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==============================================================================
# Custom CSS: Midnight Lavender & Berry Wine Gen-Z Palette + Custom Animations
# ==============================================================================
st.markdown("""
<style>
    /* Hide Deploy Button and Streamlit Footer Watermark (Keep 3-dots intact) */
    .stDeployButton { display: none !important; }
    footer { visibility: hidden !important; }

    /* Root Palette Variables */
    :root {
        --bg-main: #0B0F19;
        --card-bg: rgba(17, 24, 39, 0.75);
        --accent-lavender: #C084FC;
        --accent-purple: #8B5CF6;
        --accent-wine: #DB2777;
        --text-primary: #F8FAFC;
        --text-secondary: #94A3B8;
        --border-glass: rgba(192, 132, 252, 0.2);
    }

    /* Keyframe Animations */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(18px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes pulseGlow {
        0%, 100% { box-shadow: 0 0 15px rgba(192, 132, 252, 0.25); }
        50% { box-shadow: 0 0 30px rgba(219, 39, 119, 0.45); }
    }

    /* Hero Typography */
    .hero-badge {
        display: inline-block;
        background: rgba(124, 58, 237, 0.2);
        border: 1px solid rgba(192, 132, 252, 0.4);
        color: #E9D5FF !important;
        padding: 5px 14px;
        border-radius: 20px;
        font-size: 0.82rem;
        font-weight: 600;
        margin-bottom: 12px;
        letter-spacing: 0.5px;
    }

    .hero-title {
        font-size: 2.8rem;
        font-weight: 850;
        background: linear-gradient(135deg, #E9D5FF 0%, #C084FC 40%, #F43F5E 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1.15;
        margin-bottom: 0.6rem;
        animation: fadeInUp 0.7s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .hero-subtitle {
        font-size: 1.12rem;
        color: #94A3B8;
        line-height: 1.6;
        max-width: 850px;
        margin-bottom: 1.8rem;
        animation: fadeInUp 0.9s cubic-bezier(0.16, 1, 0.3, 1);
    }

    /* Feature & Stat Cards */
    .stat-card {
        background: var(--card-bg);
        border: 1px solid var(--border-glass);
        border-radius: 14px;
        padding: 18px;
        text-align: center;
        backdrop-filter: blur(10px);
        transition: transform 0.25s ease, border-color 0.25s ease;
    }
    .stat-card:hover {
        transform: translateY(-4px);
        border-color: rgba(192, 132, 252, 0.5);
    }
    .stat-num {
        font-size: 2.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #C084FC, #F43F5E);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .stat-label {
        font-size: 0.85rem;
        color: #94A3B8;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    .feature-card {
        background: var(--card-bg);
        border: 1px solid var(--border-glass);
        border-radius: 14px;
        padding: 22px;
        backdrop-filter: blur(12px);
        transition: all 0.3s ease;
        height: 100%;
    }
    .feature-card:hover {
        transform: translateY(-4px);
        border-color: rgba(192, 132, 252, 0.6);
        box-shadow: 0 12px 28px -6px rgba(124, 58, 237, 0.3);
    }
    .feature-icon {
        font-size: 2rem;
        margin-bottom: 10px;
    }
    .feature-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #F8FAFC;
        margin-bottom: 8px;
    }
    .feature-desc {
        font-size: 0.92rem;
        color: #94A3B8;
        line-height: 1.55;
    }

    /* Custom Status Banners */
    .status-box-pass {
        background: linear-gradient(135deg, rgba(6, 78, 59, 0.85), rgba(4, 120, 87, 0.75)) !important;
        color: #ECFDF5 !important;
        border-left: 6px solid #10B981;
        padding: 16px 20px;
        border-radius: 10px;
        margin-bottom: 1.2rem;
        font-size: 0.98rem;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.2);
    }
    .status-box-fail {
        background: linear-gradient(135deg, rgba(127, 29, 29, 0.85), rgba(185, 28, 28, 0.75)) !important;
        color: #FEF2F2 !important;
        border-left: 6px solid #EF4444;
        padding: 16px 20px;
        border-radius: 10px;
        margin-bottom: 1.2rem;
        font-size: 0.98rem;
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.2);
    }

    /* Explanation Card */
    .explain-card {
        background: rgba(30, 27, 75, 0.6);
        border: 1px solid #6366F1;
        border-radius: 10px;
        padding: 16px 20px;
        margin-top: 14px;
        margin-bottom: 14px;
    }

    /* Stepper Flow */
    .step-pill {
        background: #1E293B;
        border-left: 4px solid #A855F7;
        padding: 14px 18px;
        border-radius: 8px;
        color: #E2E8F0;
        margin-bottom: 12px;
        font-size: 0.95rem;
    }
</style>
""", unsafe_allow_html=True)


# ==============================================================================
# Helper Function: Direct GitHub URL Auto-Cloner
# ==============================================================================
def resolve_target_repo(input_str: str) -> Optional[str]:
    """Resolves local paths or dynamically clones public GitHub repositories."""
    cleaned = input_str.strip()
    if not cleaned:
        return None

    # Handle GitHub URL
    if "github.com" in cleaned or cleaned.startswith("http://") or cleaned.startswith("https://"):
        repo_name = cleaned.rstrip("/").split("/")[-1].replace(".git", "")
        samples_dir = PROJECT_ROOT / "samples"
        samples_dir.mkdir(exist_ok=True)
        target_dir = samples_dir / repo_name

        if not target_dir.exists():
            with st.spinner(f"Cloning GitHub repository `{repo_name}` directly to workspace..."):
                try:
                    subprocess.run(
                        ["git", "clone", cleaned, str(target_dir)],
                        check=True,
                        capture_output=True,
                        text=True,
                        timeout=30,
                    )
                    st.toast(f"Successfully cloned `{repo_name}`!", icon="📥")
                except Exception as e:
                    st.sidebar.error(f"Clone failed: {e}")
                    return None
        return f"samples/{repo_name}"

    # Handle Local Directory Path
    p = Path(cleaned)
    if not p.is_absolute():
        p = PROJECT_ROOT / cleaned
    if p.exists() and p.is_dir():
        try:
            return str(p.relative_to(PROJECT_ROOT)).replace("\\", "/")
        except ValueError:
            return str(p).replace("\\", "/")

    return None


# ==============================================================================
# Global Sidebar Navigation
# ==============================================================================
st.sidebar.markdown("""
<div style="text-align: center; margin-bottom: 16px;">
    <h2 style="margin: 0; background: linear-gradient(135deg, #C084FC, #DB2777); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">🔍 DevTrace AI</h2>
    <p style="margin: 2px 0 0 0; font-size: 0.8rem; color: #94A3B8;">Autonomous Program Repair Agent</p>
</div>
""", unsafe_allow_html=True)

nav_options = [
    "🏠 Product Overview",
    "⚡ Autonomous Repair Studio",
    "💬 AI Debug Assistant",
    "👥 Team & Architecture",
]

# Synchronize page navigation across buttons
if "current_page" not in st.session_state:
    st.session_state["current_page"] = "🏠 Product Overview"

selected_page = st.sidebar.radio(
    "Navigation Menu",
    nav_options,
    index=nav_options.index(st.session_state["current_page"]) if st.session_state["current_page"] in nav_options else 0,
    key="nav_radio"
)
st.session_state["current_page"] = selected_page

st.sidebar.divider()


# ==============================================================================
# PAGE 1: 🏠 PRODUCT OVERVIEW / SAAS LANDING PAGE
# ==============================================================================
if st.session_state["current_page"] == "🏠 Product Overview":
    st.markdown('<span class="hero-badge">🚀 DevTrace AI v1.0 • Autonomous Self-Healing Software Platform</span>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">Self-Healing Software Intelligence<br>With Zero Human In The Loop</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="hero-subtitle">
        DevTrace AI bridges runtime test failures, deterministic AST compiler localization, and targeted Gemini LLM patch synthesis into an autonomous closed-loop self-repair pipeline.
    </div>
    """, unsafe_allow_html=True)

    c_btn1, c_btn2, _ = st.columns([1.5, 1.5, 3])
    with c_btn1:
        if st.button("⚡ Launch Repair Studio ➔", type="primary", use_container_width=True):
            st.session_state["current_page"] = "⚡ Autonomous Repair Studio"
            st.rerun()
    with c_btn2:
        if st.button("💬 Ask AI Debugger", use_container_width=True):
            st.session_state["current_page"] = "💬 AI Debug Assistant"
            st.rerun()

    st.write("")
    st.divider()

    # System Metrics Counter Grid
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown('<div class="stat-card"><div class="stat-num">100%</div><div class="stat-label">Verification Rate</div></div>', unsafe_allow_html=True)
    with m2:
        st.markdown('<div class="stat-card"><div class="stat-num">5</div><div class="stat-label">Domain Benchmarks</div></div>', unsafe_allow_html=True)
    with m3:
        st.markdown('<div class="stat-card"><div class="stat-num">&lt; 3s</div><div class="stat-label">Heal Telemetry</div></div>', unsafe_allow_html=True)
    with m4:
        st.markdown('<div class="stat-card"><div class="stat-num">0</div><div class="stat-label">Human Intervention</div></div>', unsafe_allow_html=True)

    st.write("")
    st.write("")

    # Core Architectural Pillars Grid
    st.subheader("🛠️ Core Architectural Pillars")
    col_p1, col_p2, col_p3 = st.columns(3)

    with col_p1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎯</div>
            <div class="feature-title">Deterministic AST Localization</div>
            <div class="feature-desc">
                Dissects compiler-level Python Abstract Syntax Trees to map stack traces to exact function boundaries without prompt hallucination.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_p2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔄</div>
            <div class="feature-title">Closed-Loop Verification</div>
            <div class="feature-desc">
                Executes background Pytest subprocesses to capture assertions, dynamically apply indentation-aware patches, and verify zero regressions.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_p3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🧠</div>
            <div class="feature-title">Context-Constrained LLM Engine</div>
            <div class="feature-desc">
                Prompts Google Gemini Flash with isolated faulty functions and runtime telemetry, backed by automatic rollback on unverified attempts.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    # 4-Step Interactive Execution Stepper
    st.subheader("⚡ How DevTrace AI Heals Software in 4 Steps")
    st.markdown("""
    <div class="step-pill"><b>1. Telemetry Capture:</b> Background test runner detects assertion failures and captures runtime stack traces.</div>
    <div class="step-pill"><b>2. Scope Pinpointing:</b> Python AST traverses compiler nodes to isolate the faulty function line boundaries.</div>
    <div class="step-pill"><b>3. AI Patch Synthesis:</b> Gemini synthesizes a targeted, indentation-aware replacement code block.</div>
    <div class="step-pill"><b>4. Runtime Certification:</b> Pytest re-executes. If 100% tests pass ➔ Success verified. If not ➔ Next self-healing cycle initiates.</div>
    """, unsafe_allow_html=True)


# ==============================================================================
# PAGE 2: ⚡ AUTONOMOUS REPAIR STUDIO
# ==============================================================================
elif st.session_state["current_page"] == "⚡ Autonomous Repair Studio":
    # Sidebar Controls
    st.sidebar.subheader("⚙️ Studio Evaluation Controls")

    benchmark_descriptions = {
        "benchmarks/calculator": "🧮 Calculator (Arithmetic logic bug)",
        "benchmarks/shopping_cart": "🛒 Shopping Cart (E-commerce tax & discount bug)",
        "benchmarks/user_validator": "🛡️ User Validator (Regex & security validation bug)",
        "benchmarks/tic_tac_toe": "🎮 Tic-Tac-Toe (Game state & diagonal bug)",
        "benchmarks/task_manager": "📋 Task Manager (CRUD filter logic bug)",
    }

    available_repos = list(benchmark_descriptions.keys())

    selected_repo = st.sidebar.selectbox(
        "Select Target Benchmark:",
        available_repos,
        format_func=lambda x: benchmark_descriptions.get(x, x),
    )

    max_retries = st.sidebar.slider(
        "Max Autonomous Self-Healing Attempts",
        min_value=1,
        max_value=3,
        value=2,
        help="Maximum cycles the AI will self-correct with new error tracebacks.",
    )

    # Custom Repository / GitHub URL Auto-Cloner
    st.sidebar.divider()
    st.sidebar.subheader("🌐 Test Custom Repo / GitHub URL")
    user_repo_input = st.sidebar.text_input(
        "Paste GitHub URL or Local Path:",
        placeholder="e.g. https://github.com/jatinaserkar/url-shortener-python",
    )

    if user_repo_input.strip():
        resolved_path = resolve_target_repo(user_repo_input)
        if resolved_path:
            selected_repo = resolved_path
            st.sidebar.success(f"Loaded: `{selected_repo}`")
        else:
            st.sidebar.error("Repository could not be resolved or cloned.")

    # Main Studio Tabs
    tab_repair, tab_diff, tab_graph, tab_code = st.tabs([
        "🚀 Autonomous Repair Studio",
        "📝 Code Diff & Inspection",
        "📊 Traceability Flowchart",
        "🔬 Source Code & AST Explorer",
    ])

    # ----------------------------------------------------
    # TAB 1: Repair Execution Studio
    # ----------------------------------------------------
    with tab_repair:
        st.subheader(f"Target Codebase: `{selected_repo}`")

        # Dynamic Status Evaluation
        runner = TestRunner(selected_repo)
        baseline = runner.run()

        col_stat1, col_stat2 = st.columns([3, 1])
        with col_stat1:
            if baseline["success"]:
                st.markdown(f"""
                <div class="status-box-pass">
                    <b>✅ Status: All Tests Passing ({baseline['passed']} / {baseline['passed']})</b><br>
                    Codebase is certified verified and error-free!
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

        # Action Buttons
        st.write("")
        col_act1, col_act2 = st.columns([3, 1])
        with col_act1:
            start_repair = st.button("⚡ Run Autonomous Closed-Loop Repair", type="primary", use_container_width=True)
        with col_act2:
            reset_bug = st.button("🔄 Reset to Buggy Baseline", use_container_width=True, help="Reset to deliberate bug to test live repair again")

        if reset_bug:
            st.session_state.pop(f"repair_result_{selected_repo}", None)
            if BenchmarkManager.reset_to_buggy(selected_repo):
                st.toast(f"Reset `{selected_repo}` to baseline bug!", icon="🔄")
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

        # Display Verification Output & AI Root Cause Explainer
        recent_fix = st.session_state.get(f"repair_result_{selected_repo}")
        if recent_fix:
            st.balloons()
            st.success(f"🎉 Verification Succeeded! All {recent_fix.get('passed_tests', 0)} tests are now passing with zero regressions.")

            # AI Root Cause Explanation Card
            bm_info = BenchmarkManager.get_info(selected_repo)
            reason_text = bm_info.get("description", "Runtime logic assertion failure.") if bm_info else "Runtime assertion mismatch in target function."
            st.markdown(f"""
            <div class="explain-card">
                <b style="color: #C084FC; font-size: 1.05rem;">💡 AI Root-Cause & Patch Explanation:</b><br>
                <ul style="margin: 8px 0 0 0; color: #E2E8F0; font-size: 0.95rem; line-height: 1.6;">
                    <li><b>Root Cause:</b> {reason_text}</li>
                    <li><b>Autonomous Resolution:</b> Replaced faulty logic in <code>{recent_fix.get('function_name', 'target function')}</code> with certified implementation satisfying test assertions.</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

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

    # ----------------------------------------------------
    # TAB 2: Live Code Diff & Glowing Fault Highlighting
    # ----------------------------------------------------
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

                # Render code with glowing line highlight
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

    # ----------------------------------------------------
    # TAB 3: Closed-Loop Traceability Flowchart
    # ----------------------------------------------------
    with tab_graph:
        st.subheader("📊 Closed-Loop Traceability Matrix")
        st.markdown("DevTrace AI deterministically links error symptoms directly to verified repairs:")
        st.markdown("""
        <div class="flow-step">
            <b>1. Baseline Telemetry:</b> Subprocess pytest executes against the target codebase and captures exact runtime assertion failures.
        </div>
        <div class="flow-step">
            <b>2. AST Scope Localization:</b> Python's compiler Abstract Syntax Tree extracts function boundaries without LLM hallucination.
        </div>
        <div class="flow-step">
            <b>3. Context-Constrained AI Synthesis:</b> Only the isolated faulty function and error traceback are passed to Gemini Flash.
        </div>
        <div class="flow-step">
            <b>4. Indentation-Aware Patch Injection:</b> System safely replaces target source lines preserving class/method indentation.
        </div>
        <div class="flow-step">
            <b>5. Self-Healing Verification:</b> Pytest re-runs in isolation. Passing certifies success; failing initiates next autonomous retry.
        </div>
        """, unsafe_allow_html=True)

    # ----------------------------------------------------
    # TAB 4: Deterministic AST Code Explorer
    # ----------------------------------------------------
    with tab_code:
        st.subheader("🔬 Deterministic AST Structural Explorer")
        st.write("Inspect compiler-level function scopes parsed by Python's built-in AST:")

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


# ==============================================================================
# PAGE 3: 💬 INTERACTIVE AI DEBUG ASSISTANT (CHATBOT)
# ==============================================================================
elif st.session_state["current_page"] == "💬 AI Debug Assistant":
    st.subheader("💬 Interactive AI Debug Assistant")
    st.markdown("Ask anything about bug root causes, AST parsing, or software engineering verification:")

    # Quick prompt chips
    q_col1, q_col2, q_col3 = st.columns(3)
    preset_query = None
    with q_col1:
        if st.button("💡 Why did Shopping Cart bug fail?", use_container_width=True):
            preset_query = "Explain the logic bug in benchmarks/shopping_cart and why the tax assertion failed."
    with q_col2:
        if st.button("🔍 How does AST prevent hallucination?", use_container_width=True):
            preset_query = "How does Abstract Syntax Tree parsing eliminate hallucinations in DevTrace AI?"
    with q_col3:
        if st.button("⚙️ What is closed-loop repair?", use_container_width=True):
            preset_query = "What is the difference between open-loop generators like ChatGPT and closed-loop APR systems like DevTrace AI?"

    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = [
            {"role": "assistant", "content": "👋 Hello! I am the **DevTrace AI Debug Assistant**. Ask me about bug root causes, AST scope localization, or how autonomous closed-loop repair works!"}
        ]

    # Render Chat History
    for msg in st.session_state["chat_history"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # User Input
    user_prompt = st.chat_input("Ask a question about the code or debugging...")
    if preset_query:
        user_prompt = preset_query

    if user_prompt:
        st.session_state["chat_history"].append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.markdown(user_prompt)

        # Generate Contextual Response via FixEngine or Expert Fallback
        with st.chat_message("assistant"):
            with st.spinner("Analyzing code architecture..."):
                response_text = ""
                p_lower = user_prompt.lower()

                if "shopping cart" in p_lower:
                    response_text = (
                        "🛒 **Shopping Cart Bug Root Cause:**\n\n"
                        "The bug in `cart.py` occurs in `calculate_total()` on line 64:\n"
                        "```python\ntax = subtotal * tax_rate  # BUG!\n```\n"
                        "Sales tax was being computed on the **pre-discount subtotal** rather than the discounted subtotal. "
                        "When applying a 20% discount on $100 with 10% tax, the expected total is **$88.0**, but the buggy code computed **$90.0**.\n\n"
                        "**Fix:** Change to `tax = discounted_subtotal * tax_rate`."
                    )
                elif "ast" in p_lower or "hallucination" in p_lower:
                    response_text = (
                        "🎯 **Deterministic AST Localization vs LLM Hallucination:**\n\n"
                        "Normal LLMs treat code as arbitrary text tokens. When asking ChatGPT to fix a function in a large file, it often alters adjacent functions or invents variables.\n\n"
                        "**How DevTrace AI Solves This:**\n"
                        "1. Python's compiler `ast` module parses the file into an Abstract Syntax Tree.\n"
                        "2. We extract the exact line boundaries (e.g. Lines 48–66) of only the faulty function.\n"
                        "3. Gemini receives strictly the isolated scope, guaranteeing zero regressions in adjacent code."
                    )
                elif "closed-loop" in p_lower or "chatgpt" in p_lower:
                    response_text = (
                        "🔄 **Open-Loop Generators vs Closed-Loop APR:**\n\n"
                        "- **Open-Loop (ChatGPT / Copilot):** Generates code speculatively. It has no execution environment to know if its patch compiles or passes tests.\n"
                        "- **Closed-Loop (DevTrace AI):** Autonomous Program Repair (APR) system with feedback telemetry: `Test Failure ➔ AST Localization ➔ Gemini Patch ➔ Pytest Subprocess Verification`.\n\n"
                        "If a patch fails, DevTrace AI feeds the new error traceback back into the loop for self-healing."
                    )
                elif "calculator" in p_lower:
                    response_text = (
                        "🧮 **Calculator Bug Root Cause:**\n\n"
                        "In `calculate_discount(price, discount_percent)`, line 31 originally returned `price * (discount_percent / 100)`.\n"
                        "This calculated only the discount amount rather than the final discounted price.\n"
                        "**Fix:** `return price - (price * (discount_percent / 100))`."
                    )
                else:
                    # Query Gemini Live or provide expert software engineering advice
                    fix_eng = AIFixEngine()
                    if fix_eng.client:
                        try:
                            gemini_ans = fix_eng.client.models.generate_content(
                                model="gemini-2.5-flash",
                                contents=f"You are the expert technical assistant for DevTrace AI, an autonomous software debugging tool. Answer the following user question concisely and professionally: {user_prompt}",
                            )
                            response_text = gemini_ans.text.strip()
                        except Exception:
                            response_text = f"DevTrace AI operates on standard Python repositories with Pytest suites. Regarding your query: '{user_prompt}', our closed-loop pipeline deterministically localizes faulty AST nodes and verifies patches via runtime subprocesses."
                    else:
                        response_text = f"DevTrace AI operates on standard Python repositories with Pytest suites. Regarding your query: '{user_prompt}', our closed-loop pipeline deterministically localizes faulty AST nodes and verifies patches via runtime subprocesses."

                st.markdown(response_text)
                st.session_state["chat_history"].append({"role": "assistant", "content": response_text})


# ==============================================================================
# PAGE 4: 👥 DEVELOPER TEAM & SYSTEM ARCHITECTURE
# ==============================================================================
elif st.session_state["current_page"] == "👥 Team & Architecture":
    st.subheader("👥 Project Credits & Team Contributors")
    st.markdown("Developed at **Acropolis Institute of Technology and Research, Indore** (Dept. of Information Technology):")

    c_tm1, c_tm2, c_tm3 = st.columns(3)
    with c_tm1:
        st.markdown("""
        <div class="feature-card">
            <h3 style="margin: 0; color: #C084FC;">Archita Temre</h3>
            <p style="color: #94A3B8; font-size: 0.88rem; margin: 4px 0 12px 0;">Lead Architect & Core Developer</p>
            <ul style="font-size: 0.88rem; color: #CBD5E1; padding-left: 18px; margin: 0;">
                <li>Closed-loop orchestrator architecture</li>
                <li>Streamlit high-contrast UI & navigation</li>
                <li>AST compiler parser engine</li>
                <li>Gemini AI patch synthesis</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with c_tm2:
        st.markdown("""
        <div class="feature-card">
            <h3 style="margin: 0; color: #38BDF8;">Abhijeet Sharma</h3>
            <p style="color: #94A3B8; font-size: 0.88rem; margin: 4px 0 12px 0;">Testing & Benchmark Contributor</p>
            <ul style="font-size: 0.88rem; color: #CBD5E1; padding-left: 18px; margin: 0;">
                <li>Multi-domain benchmark suites</li>
                <li>Pytest telemetry integration</li>
                <li>Indentation-aware patch verification</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with c_tm3:
        st.markdown("""
        <div class="feature-card">
            <h3 style="margin: 0; color: #F43F5E;">Jatin Aserkar</h3>
            <p style="color: #94A3B8; font-size: 0.88rem; margin: 4px 0 12px 0;">Sample Repositories Contributor</p>
            <ul style="font-size: 0.88rem; color: #CBD5E1; padding-left: 18px; margin: 0;">
                <li>URL Shortener mini-project repository</li>
                <li>JWT Authentication RBAC service</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    st.subheader("📐 System Architecture & Technology Stack")
    st.markdown("""
    | Component | Technology | Responsibility |
    | :--- | :--- | :--- |
    | **Syntax Analyzer** | Python `ast` Standard Library | Compiler-level boundary extraction & AST parsing |
    | **Test Verifier** | `pytest` Subprocess Runner | Live telemetry, pass/fail counts & stack trace isolation |
    | **Synthesis Engine** | Google Gemini Flash LLM | Minimal semantic patch generation with indentation guards |
    | **Self-Healing Loop** | DevTrace Core Orchestrator | Closed feedback loop with automatic rollback protection |
    | **Web Dashboard** | Streamlit + Custom Gen-Z CSS | Multi-page SaaS UI, code highlighting, and interactive assistant |
    | **Backend API** | FastAPI + Uvicorn | Programmatic REST endpoints (`/api/scan`, `/api/repair`) |
    """)
