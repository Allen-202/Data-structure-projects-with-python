'''
A lecturer wants to maintain a list of students waiting for consultation. Students join at the end 
and the first student should be served first. Implement this using a Python list. 
'''

class ConsultationQueue:
    def __init__(self):
        self.queue = []

    def join_queue(self, student_name):
        self.queue.append(student_name)

    def serve_student(self):
        if self.queue:
            return self.queue.pop(0)  # Serve the first student
        else:
            return None  # No students in the queue

    def display_queue(self):
        return self.queue
    
    
queue = ConsultationQueue()
