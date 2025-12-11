import random

class DiskScheduler:
    def __init__(self, start_head, requests, disk_size=200):
        self.start_head = start_head
        self.original_requests = requests.copy()
        self.disk_size = disk_size

    def calculate_thm(self, sequence):
        """Helper to calculate Total Head Movement from a sequence path."""
        thm = 0
        current = sequence[0]
        for next_track in sequence[1:]:
            thm += abs(next_track - current)
            current = next_track
        return thm

    # --- Algorithms ---

    def run_fcfs(self):
        """First Come First Serve"""
        sequence = [self.start_head] + self.original_requests
        thm = self.calculate_thm(sequence)
        return sequence, thm

    def run_sstf(self):
        """Shortest Seek Time First"""
        current = self.start_head
        sequence = [current]
        temp_reqs = self.original_requests.copy()
        
        while temp_reqs:
            closest_req = min(temp_reqs, key=lambda x: abs(x - current))
            sequence.append(closest_req)
            current = closest_req
            temp_reqs.remove(closest_req)
            
        thm = self.calculate_thm(sequence)
        return sequence, thm

    def run_scan(self):
        """SCAN (Elevator) Algorithm"""
        current = self.start_head
        sequence = [current]
        temp_reqs = self.original_requests.copy()
        
        # Sort and split requests
        temp_reqs.sort()
        left = [r for r in temp_reqs if r < current]
        right = [r for r in temp_reqs if r >= current]
        
        # Scan Right (Up) then Left (Down)
        # Move through right side
        for r in right:
            sequence.append(r)
        
        # If we need to turn around, go to the end of disk first
        if left:
            if sequence[-1] != self.disk_size - 1:
                sequence.append(self.disk_size - 1)
            # Now move left
            for r in reversed(left):
                sequence.append(r)
                
        thm = self.calculate_thm(sequence)
        return sequence, thm

    def run_ai_agent(self):
        """
        AI-Based Scheduler (Weighted Cost Function).
        Optimizes for a balance of Efficiency (Distance) and Fairness (Wait Time).
        """
        current = self.start_head
        sequence = [current]
        # Create a list of dicts to track 'age' of requests
        temp_reqs = [{'val': r, 'age': 0} for r in self.original_requests]
        
        # AI Weights
        W_DIST = 1.0  # Weight for distance
        W_AGE = 2.0   # Weight for waiting time (Higher = less starvation)
        
        while temp_reqs:
            best_score = float('inf')
            best_req_idx = -1
            
            for i, req in enumerate(temp_reqs):
                dist = abs(req['val'] - current)
                age = req['age']
                
                # Cost function: Minimize Distance, Maximize Age (by subtracting it)
                score = (dist * W_DIST) - (age * W_AGE)
                
                if score < best_score:
                    best_score = score
                    best_req_idx = i
            
            # Pick best request
            chosen = temp_reqs.pop(best_req_idx)
            current = chosen['val']
            sequence.append(current)
            
            # Age the remaining requests
            for req in temp_reqs:
                req['age'] += 1
                
        thm = self.calculate_thm(sequence)
        return sequence, thm
