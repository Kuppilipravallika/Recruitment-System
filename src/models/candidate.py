class Candidate:
    def __init__(self, id, name, email, resume):
        self.id = id
        self.name = name
        self.email = email
        self.resume = resume

    def __repr__(self):
        return f"<Candidate {self.name}>"