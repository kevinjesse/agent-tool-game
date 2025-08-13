import plots
import animations

def run_turn(plot_title, tool_name, current_state, difficulty):
    """
    Processes a single turn of the game, now aware of difficulty and traps.
    """
    plot = plots.get_plot(plot_title)
    tool = plot["tools"].get(tool_name)
    if not tool:
        return "ERROR: Tool not found for this case.", current_state, ["[ ERROR ]"]

    # If a trap is used, the case is immediately failed.
    if tool.is_trap:
        tool.success_effect(current_state)
        message = animations.get_consistent_random_choice(current_state, tool.success_messages)
        animation_sequence = animations.get_animation_sequence(plot_title, tool_name, current_state, success=True)
        return message, current_state, animation_sequence

    is_success = tool.check_preconditions(current_state)
    
    if is_success:
        tool.success_effect(current_state)
        message = animations.get_consistent_random_choice(current_state, tool.success_messages)
    else:
        if difficulty == 'Easy':
            message = animations.get_consistent_random_choice(current_state, tool.easy_failure_messages)
        else:
            message = animations.get_consistent_random_choice(current_state, tool.failure_messages)
    
    animation_sequence = animations.get_animation_sequence(plot_title, tool_name, current_state, success=is_success)
    
    return message, current_state, animation_sequence
