from django import template

register = template.Library()

@register.filter
def get_item(dictionary, key):
    """Get an item from a dictionary by key."""
    if dictionary:
        return dictionary.get(key)
    return None


@register.filter
def range_filter(value):
    """Return a range of numbers as a list."""
    return range(value)

# @register.filter
# def get_attendance(dictionary, student_id):
#     """Get the attendance count for a specific status from the student's attendance data."""
#     # Check if the dictionary contains the student's attendance data
#     if isinstance(dictionary, dict):
#         student_attendance = dictionary.get(student_id)
#         print(f' ==> [Line 24]: \033[38;2;238;60;181m[student_attendance]\033[0m({type(student_attendance).__name__}) = \033[38;2;52;150;219m{student_attendance}\033[0m')
#         if student_attendance:
#             print(f' ==> [Line 27]: \033[38;2;196;46;143m[student_attendance]\033[0m({type(student_attendance).__name__}) = \033[38;2;44;109;156m{student_attendance}\033[0m')
#             return student_attendance
#     return {}