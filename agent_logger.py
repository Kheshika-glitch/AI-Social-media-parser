class AgentLogger:
    
    def __init__(self):
        self.logs = []

    def log(self, step, data):
        self.logs.append({
            "step": step,
            "data": data
        })

    def export(self):
        return self.logs
