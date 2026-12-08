# Goal: Delete the node containing 'target'
temp = head       # Starts at the beginning to search
pre = None        # Tracks the node behind 'temp'

while temp is not None and temp.data != target:
    pre = temp        # Move 'pre' forward to 'temp'
    temp = temp.next  # Move 'temp' to the next node

# Unlink the target node using 'pre'
if temp is not None:
    pre.next = temp.next
