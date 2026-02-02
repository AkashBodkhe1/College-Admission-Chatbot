import re

class CollegeAdmissionBot:
    def __init__(self):
        self.name = ""
        self.course = ""
        self.goal = ""
        self.asked_course = False
        self.asked_goal = False

    def greet(self):
        print(" Hello! I am a College Admission Assistant.")
        self.name = input("Please enter your name: ").strip()
        print(f"\nHello {self.name}! ")
        print("I can help you with college admissions, courses, exams, and placements.\n")

    def respond(self, user_input):
        user_input = user_input.lower()

        #COURSE INTEREST
        if re.search(r"\b(btech|engineering|be)\b", user_input):
            self.course = "Engineering"
            if not self.asked_course:
                self.asked_course = True
                return (
                    "Great choice! Engineering has many opportunities.\n"
                    "Which branch are you interested in?\n"
                    "• Computer Science\n"
                    "• AI & ML\n"
                    "• IT\n"
                    "• Mechanical\n"
                )

        #BRANCH
        if re.search(r"\b(cse|computer|ai|ml|it|mechanical|civil|electrical)\b", user_input):
            return (
                "Nice! That branch has good scope.\n"
                "Have you decided which entrance exams you will appear for?\n"
                "Examples: JEE, CET, COMEDK"
            )

        #ENTRANCE EXAMS
        if re.search(r"\b(jee|cet|comedk)\b", user_input):
            return (
                "Good plan \n"
                "Focus on entrance exam scores, college ranking, and placements.\n"
                "Do you want guidance on colleges or preparation tips?"
            )

        #PLACEMENT GOAL
        if re.search(r"\b(placement|mnc|job|company)\b", user_input):
            self.goal = "MNC Placement"
            if not self.asked_goal:
                self.asked_goal = True
                return (
                    "That’s a strong goal \n"
                    "For MNC placements, focus on:\n"
                    "• Good college with placements\n"
                    "• Strong DSA & coding\n"
                    "• Internships & projects\n"
                    "Would you like college suggestions?"
                )

        #COLLEGE SUGGESTION
        if re.search(r"\b(college|suggest|recommend)\b", user_input):
            return (
                "Top factors while choosing a college:\n"
                "• Placement record\n"
                "• Industry exposure\n"
                "• Faculty\n"
                "• Alumni network\n\n"
                "Would you like recommendations based on Maharashtra or All India?"
            )

        #EXIT
        if re.search(r"\b(exit|quit|bye|thank you)\b", user_input):
            return f"All the best {self.name}! 🎓 Feel free to come back anytime."

        #FALLBACK
        return (
            "I didn’t fully understand that \n"
            "You can ask me about:\n"
            "• Courses\n"
            "• Entrance exams\n"
            "• College selection\n"
            "• Placements"
        )

    def chat(self):
        self.greet()
        while True:
            user_input = input("\nYou: ")
            reply = self.respond(user_input)
            print("\nBot:", reply)
            if "All the best" in reply:
                break



if __name__ == "__main__":
    bot = CollegeAdmissionBot()
    bot.chat()
