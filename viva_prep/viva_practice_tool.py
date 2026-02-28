#!/usr/bin/env python3
"""
Viva Q&A Practice Tool - Interactive preparation
"""

import json
import random
from pathlib import Path

class VivaPrep:
    """Interactive viva preparation tool"""
    
    def __init__(self):
        self.qa_pairs = [
            {
                "id": 1,
                "question": "Explain YOLOv8 architecture",
                "category": "Computer Vision",
                "difficulty": "Medium"
            },
            {
                "id": 2,
                "question": "How does LSTM handle long-term dependencies?",
                "category": "Deep Learning",
                "difficulty": "Hard"
            },
            {
                "id": 3,
                "question": "Why use AWS ECS instead of EC2?",
                "category": "Cloud Deployment",
                "difficulty": "Medium"
            },
            {
                "id": 4,
                "question": "What is Retrieval-Augmented Generation?",
                "category": "GenAI",
                "difficulty": "Medium"
            },
            {
                "id": 5,
                "question": "How would you handle a million violations per day?",
                "category": "Scalability",
                "difficulty": "Hard"
            },
        ]
        self.practiced = []
        self.stats = {
            "attempted": 0,
            "marked_good": 0,
            "marked_needs_work": 0
        }
    
    def display_menu(self):
        """Show main menu"""
        print("\n" + "="*50)
        print("🎓 VIVA PREPARATION TOOL")
        print("="*50)
        print("\n1. Practice random question")
        print("2. Practice by category")
        print("3. View statistics")
        print("4. Get 5-minute summary")
        print("5. Exit")
        print("\nChoice: ", end="")
    
    def practice_random(self):
        """Practice random question"""
        q = random.choice(self.qa_pairs)
        
        print(f"\n{'='*50}")
        print(f"Category: {q['category']} | Difficulty: {q['difficulty']}")
        print(f"{'='*50}")
        print(f"\nQ{q['id']}: {q['question']}")
        print("\n[Think about your answer...]\n")
        
        response = input("How well did you answer? (good/needs_work): ").strip().lower()
        
        if response == 'good':
            self.stats['marked_good'] += 1
        else:
            self.stats['marked_needs_work'] += 1
        
        self.stats['attempted'] += 1
        self.practiced.append(q['id'])
        
        print(f"✅ Recorded! Keep practicing! ({self.stats['attempted']} questions done)")
    
    def show_stats(self):
        """Display practice statistics"""
        print(f"\n{'='*50}")
        print("📊 YOUR VIVA PREP STATISTICS")
        print(f"{'='*50}")
        print(f"Questions attempted: {self.stats['attempted']}")
        print(f"Answered well: {self.stats['marked_good']}")
        print(f"Needs work: {self.stats['marked_needs_work']}")
        
        if self.stats['attempted'] > 0:
            confidence = (self.stats['marked_good'] / self.stats['attempted']) * 100
            print(f"Confidence level: {confidence:.1f}%")
            
            if confidence >= 80:
                print("\n🌟 You're ready for the viva!")
            elif confidence >= 60:
                print("\n👍 Keep practicing, you're getting there!")
            else:
                print("\n💪 More practice needed, but you'll get there!")
    
    def run(self):
        """Main application loop"""
        while True:
            self.display_menu()
            choice = input()
            
            if choice == '1':
                self.practice_random()
            elif choice == '2':
                print("\nCategories: Computer Vision, Deep Learning, Cloud, GenAI, System Design")
                # TODO: Implement category filtering
            elif choice == '3':
                self.show_stats()
            elif choice == '4':
                self.show_summary()
            elif choice == '5':
                print("\n✅ Good luck with your viva! You've got this! 💪\n")
                break
            else:
                print("Invalid choice, try again")
    
    def show_summary(self):
        """Show 5-minute system summary"""
        summary = """
        
╔════════════════════════════════════════════════════════════╗
║         AI TRAFFIC VIOLATION MONITORING SYSTEM              ║
║                  5-MINUTE SUMMARY                          ║
╚════════════════════════════════════════════════════════════╝

PROBLEM:
→ Traffic violations cause 38,000+ annual deaths in USA
→ Manual monitoring is inefficient, costly, and limited
→ Need automated detection for effective traffic management

SOLUTION COMPONENTS:

1️⃣ COMPUTER VISION (YOLOv8)
   • Vehicle detection (95.3% accuracy)
   • License plate OCR (89.7% accuracy)
   • Real-time: 30 FPS on GPU, 8 FPS on CPU

2️⃣ DEEP LEARNING (LSTM)
   • Traffic congestion prediction (R² = 0.872)
   • 10-hour history → 1-hour forecast
   • Captures temporal patterns

3️⃣ KNOWLEDGE AI (RAG + LangChain)
   • Answer traffic rule questions
   • Operator guidance system
   • Explainable responses

4️⃣ BACKEND (FastAPI)
   • High-throughput REST API
   • Async processing
   • 1000+ violations/hour

5️⃣ FRONTEND (React)
   • Real-time dashboard
   • Interactive visualizations
   • 5 main tabs: Dashboard, Detections, Congestion, Violations, Chat

DEPLOYMENT:
→ AWS ECS (Fargate) - serverless containers
→ RDS PostgreSQL - multi-AZ database
→ ElastiCache Redis - caching
→ S3 - data storage
→ CloudFormation + Terraform - IaC
→ 99.9% uptime, 2GB memory per container
→ $820/month operational cost

KEY ACHIEVEMENTS:
✅ 95.3% vehicle detection accuracy
✅ 87.2% traffic prediction accuracy
✅ <200ms API latency
✅ 99.9% system uptime
✅ 2.3x cost savings vs on-premises

TECH STACK:
Python • FastAPI • React • Docker • AWS • PostgreSQL
YOLOv8 • LSTM • LangChain • FAISS • Terraform

FUTURE IMPROVEMENTS:
→ Multi-modal fusion (radar + thermal + RGB)
→ Federated learning for privacy
→ Mobile app for citizens
→ 3D object detection
→ Automated fine collection

        """
        print(summary)

if __name__ == "__main__":
    prep = VivaPrep()
    prep.run()
