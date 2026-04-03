def validate_inputs(requests_str, head_str, size_str):
    """
    Validates user input for the disk scheduling algorithms.
    Returns:
        (True, (requests_list, head_pos, disk_size)) if valid
        (False, error_message) if invalid
    """
    try:
        # Parse requests queue
        # Handle cases where there might be spaces or empty parts due to trailing commas
        requests = [int(x.strip()) for x in requests_str.split(',') if x.strip()]
        
        # Parse head and size
        head = int(head_str.strip())
        size = int(size_str.strip())
        
        if size <= 0:
            return False, "Disk size must be greater than 0."
            
        if head < 0 or head >= size:
            return False, f"Initial head position must be between 0 and Disk Size - 1 (0 to {size-1})."
        
        for req in requests:
            if req < 0 or req >= size:
                return False, f"Request {req} is out of bounds (0 to {size-1})."
                
        if not requests:
            return False, "Request queue cannot be empty."
            
        return True, (requests, head, size)
        
    except ValueError:
        return False, "Please enter valid integers only. Ensure requests are separated by commas."
