class Job:
    def __init__(self, id, title, description, requirements):
        self.id = id
        self.title = title
        self.description = description
        self.requirements = requirements

    def __repr__(self):
        return f"<Job {self.title}>"