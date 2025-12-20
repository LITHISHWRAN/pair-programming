def insert_at_bottom(stack, item):
    if len(stack) == 0:
        stack.append(item)
        return

    top = stack.pop()
    insert_at_bottom(stack, item)
    stack.append(top)

def reverse_stack(stack):
    if len(stack) == 0:
        return

    top = stack.pop()
    reverse_stack(stack)
    insert_at_bottom(stack, top)


reverse_stack(stack)
print(stack)