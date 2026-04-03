def calculate_seek_time(sequence):
    """Helper function to calculate total seek time given a sequence of head positions."""
    return sum(abs(sequence[i] - sequence[i-1]) for i in range(1, len(sequence)))

def remove_consecutive_duplicates(sequence):
    """Helper function to remove redundant zero-distance moves."""
    if not sequence:
         return []
    cleaned_sequence = [sequence[0]]
    for s in sequence[1:]:
        if s != cleaned_sequence[-1]:
            cleaned_sequence.append(s)
    return cleaned_sequence

def fcfs(requests, head, disk_size=200):
    """First Come First Serve"""
    sequence = [head] + requests
    sequence = remove_consecutive_duplicates(sequence)
    seek_time = calculate_seek_time(sequence)
    return sequence, seek_time

def sstf(requests, head, disk_size=200):
    """Shortest Seek Time First"""
    sequence = [head]
    reqs = requests.copy()
    current_head = head
    
    while reqs:
        # Find the request with minimum seek time from current head
        closest = min(reqs, key=lambda x: abs(x - current_head))
        current_head = closest
        sequence.append(closest)
        reqs.remove(closest)
        
    sequence = remove_consecutive_duplicates(sequence)
    seek_time = calculate_seek_time(sequence)
    return sequence, seek_time

def scan(requests, head, disk_size=200):
    """SCAN (Elevator) algorithm moving towards higher numbers first"""
    sequence = [head]
    reqs = sorted(list(set(requests)))  # sorting and removing duplicates for logical processing
    
    left = [r for r in reqs if r < head]
    right = [r for r in reqs if r >= head]
    
    # SCAN always goes to the end of the disk in the current direction.
    # Assuming initial direction is "right" (towards disk_size - 1)
    for r in right:
        sequence.append(r)
        
    # Go to the end of the disk if there are requests on the left
    if left or right:
        sequence.append(disk_size - 1)
        
    for r in reversed(left):
        sequence.append(r)
        
    sequence = remove_consecutive_duplicates(sequence)
    seek_time = calculate_seek_time(sequence)
    return sequence, seek_time

def c_scan(requests, head, disk_size=200):
    """C-SCAN algorithm moving towards higher numbers first, then jumping to 0"""
    sequence = [head]
    reqs = sorted(list(set(requests)))
    
    left = [r for r in reqs if r < head]
    right = [r for r in reqs if r >= head]
    
    for r in right:
        sequence.append(r)
    
    if left:
        sequence.append(disk_size - 1)
        # Jump to beginning
        sequence.append(0)
        
        for r in left:
            sequence.append(r)
            
    sequence = remove_consecutive_duplicates(sequence)
    seek_time = calculate_seek_time(sequence)
    return sequence, seek_time

def look(requests, head, disk_size=200):
    """LOOK algorithm, similar to SCAN but does not go to the very end of the disk"""
    sequence = [head]
    reqs = sorted(list(set(requests)))
    
    left = [r for r in reqs if r < head]
    right = [r for r in reqs if r >= head]
    
    # Assuming initial direction is "right"
    for r in right:
        sequence.append(r)
        
    # Reverses without going to disk size end
    for r in reversed(left):
        sequence.append(r)
        
    sequence = remove_consecutive_duplicates(sequence)
    seek_time = calculate_seek_time(sequence)
    return sequence, seek_time

def c_look(requests, head, disk_size=200):
    """C-LOOK algorithm, similar to C-SCAN but does not go to the extremes of the disk"""
    sequence = [head]
    reqs = sorted(list(set(requests)))
    
    left = [r for r in reqs if r < head]
    right = [r for r in reqs if r >= head]
    
    for r in right:
        sequence.append(r)
        
    # Jumps to the lowest request rather than track 0
    for r in left:
        sequence.append(r)
        
    sequence = remove_consecutive_duplicates(sequence)
    seek_time = calculate_seek_time(sequence)
    return sequence, seek_time
