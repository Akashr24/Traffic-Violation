def check_red_light_violation(signal_status, vehicle_position, stop_line):
    """
    signal_status: "RED" / "GREEN"
    vehicle_position: x coordinate
    stop_line: x coordinate
    """
    if signal_status == "RED" and vehicle_position > stop_line:
        return True
    return False
