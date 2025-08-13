import streamlit as st
from streamlit_sortables import sort_items
import time
import game_engine
import random

# --- CONFIGURATION ---
st.set_page_config(
    page_title="AI Detective",
    page_icon="🕵️",
    layout="wide"
)

# --- HELPER FUNCTIONS ---
def initialize_game():
    st.session_state.clear()
    st.session_state.page = "main_menu"

def select_plot(plot_title):
    st.session_state.page = "difficulty_select"
    st.session_state.current_plot_title = plot_title

def select_difficulty(difficulty):
    plot_title = st.session_state.current_plot_title
    plot_data = game_engine.plots.get_plot(plot_title)

    st.session_state.page = "game_view"
    st.session_state.current_plot = plot_data
    st.session_state.difficulty = difficulty

    all_tools = list(plot_data["tools"].keys())
    random.shuffle(all_tools)

    # On Hard mode, all tools start in the toolbox, workflow is empty
    st.session_state.toolbox_tools = all_tools
    st.session_state.workflow_tools = []
    if difficulty == 'Hard':
        st.session_state.toolbox_tools = all_tools
        st.session_state.workflow_tools = []
    else:
        # On Easy/Medium, correct tools start in workflow, toolbox is empty
        correct_tools = [
            key for key, tool in plot_data["tools"].items()
            if not getattr(tool, "is_red_herring", False) and not getattr(tool, "is_trap", False)
        ]
        random.shuffle(correct_tools)
        st.session_state.workflow_tools = []
        st.session_state.toolbox_tools = correct_tools

    st.session_state.log = []
    st.session_state.simulation_running = False

# --- UI RENDERING ---
if "page" not in st.session_state:
    st.session_state.page = "main_menu"

if st.session_state.page == "main_menu":
    st.title("🕵️ AI Detective: Case Files")
    st.markdown("Select a case to begin your investigation.")
    st.markdown("---")

    cols = st.columns(2)
    plot_titles = list(game_engine.plots.ALL_PLOTS.keys())
    for i, plot_title in enumerate(plot_titles):
        plot_data = game_engine.plots.get_plot(plot_title)
        with cols[i % 2]:
            st.subheader(plot_data["title"])
            st.write(f"**Victim:** {plot_data['victim']}")
            st.write(plot_data["scenario"])
            if st.button(f"Investigate '{plot_title}'", key=f"btn_{plot_title}"):
                select_plot(plot_title)
                st.rerun()
            st.markdown("---")

elif st.session_state.page == "difficulty_select":
    st.title(f"Case: {st.session_state.current_plot_title}")
    st.subheader("Select Your Difficulty")

    st.button(
        "🎓 Easy",
        on_click=select_difficulty,
        args=('Easy',),
        help="All necessary tools are provided. Receive hints on failure.",
        use_container_width=True
    )
    st.button(
        "💼 Medium",
        on_click=select_difficulty,
        args=('Medium',),
        help="The standard experience. No hints.",
        use_container_width=True
    )
    st.button(
        "🔥 Hard",
        on_click=select_difficulty,
        args=('Hard',),
        help="All tools start in the Toolbox. You must identify and discard irrelevant or dangerous tools.",
        use_container_width=True
    )

    st.markdown("---")
    if st.button("Back to Case Files"):
        initialize_game()
        st.rerun()

elif st.session_state.page == "game_view":
    plot = st.session_state.current_plot
    st.title(f"Case: {plot['title']}")
    st.caption(f"Difficulty: {st.session_state.difficulty}")

    col1, col2 = st.columns([1.2, 1.5])

    # =========================
    # INVESTIGATION TOOLS (NEW)
    # =========================
    with col1:
        st.subheader("Investigation Tools")
        st.caption("Drag tools between your Workflow and the Toolbox.")

        # Build the two containers for the new API (multi-list DnD)
        containers = [
            {"header": "Active Workflow", "items": st.session_state.workflow_tools},
            {"header": "Toolbox",         "items": st.session_state.toolbox_tools},
        ]

        # One call; multi-list DnD handled internally (stable key is important)
        sorted_containers = sort_items(
            containers,
            multi_containers=True,
            key="investigation_tools"
        )

        # Extract new lists
        new_workflow = sorted_containers[0]["items"]
        new_toolbox  = sorted_containers[1]["items"]

        # ✅ Only write back to state if something actually changed
        if new_workflow != st.session_state.workflow_tools:
            st.session_state.workflow_tools = new_workflow
        if new_toolbox != st.session_state.toolbox_tools:
            st.session_state.toolbox_tools = new_toolbox

        ordered_tool_names = st.session_state.workflow_tools

        st.markdown("---")
        if st.button(
            "▶️ Run Simulation",
            type="primary",
            use_container_width=True,
            disabled=st.session_state.get("simulation_running", False)
        ):
            st.session_state.simulation_running = True
            st.session_state.ordered_tool_names = ordered_tool_names
            st.rerun()

        if st.button("Back to Main Menu", use_container_width=True):
            initialize_game()
            st.rerun()

    # =========================
    # LIVE INVESTIGATION FEED
    # =========================
    with col2:
        st.subheader("Live Investigation Feed")

        if st.session_state.get("simulation_running", False):
            animation_placeholder = st.empty()
            log_placeholder = st.empty()
            current_state = {}
            log_messages = []

            for tool_name in st.session_state.ordered_tool_names:
                message, updated_state, animation_sequence = game_engine.run_turn(
                    st.session_state.current_plot_title,
                    tool_name,
                    current_state,
                    st.session_state.difficulty
                )
                current_state = updated_state

                for frame in animation_sequence:
                    animation_placeholder.code(frame, language=None)
                    time.sleep(3)
                time.sleep(5)
                log_messages.insert(
                    0,
                    f"**{plot['tools'][tool_name].emoji} {tool_name}** → {message}"
                )

                with log_placeholder.container():
                    for entry in log_messages:
                        if "SUCCESS" in entry or "CASE CLOSED" in entry:
                            st.markdown(
                                "<p style='color: #28a745; border-left: 3px solid #28a745; padding-left: 10px; margin-bottom: 10px;'>"
                                f"{entry}</p>",
                                unsafe_allow_html=True
                            )
                        elif any(s in entry for s in ["ERROR", "DEAD END", "INCOMPLETE", "MISTAKE"]):
                            st.markdown(
                                "<p style='color: #dc3545; border-left: 3px solid #dc3545; padding-left: 10px; margin-bottom: 10px;'>"
                                f"{entry}</p>",
                                unsafe_allow_html=True
                            )
                        else:
                            st.write(entry)

                if current_state.get("case_failed"):
                    break

            if current_state.get("case_closed"):
                st.balloons()
                st.success("### Case Closed! Your sequence was perfect.")
            elif current_state.get("case_failed"):
                st.error("### Case Compromised! A critical mistake was made.")
            else:
                st.error("### Case Cold. The sequence was flawed.")

            st.session_state.simulation_running = False
        else:
            st.info("Design your workflow and click 'Run Simulation'.")
