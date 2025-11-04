# --- Separate Interfaces ---
class Teachable:
    def teach(self):
        pass


class Researchable:
    def research(self):
        pass


class Medicable:
    def treat_patients(self):
        pass


# --- Implementing Classes ---

# 1️⃣ Professor Researcher → teaches + researches
class ProfessorResearcher(Teachable, Researchable):
    def teach(self):
        print("Teaching university students.")

    def research(self):
        print("Conducting academic research.")


# 2️⃣ Full-time Researcher → only researches
class FullTimeResearcher(Researchable):
    def research(self):
        print("Conducting full-time research projects.")


# 3️⃣ Professor Hospital Researcher → teaches + researches + treats patients
class ProfessorHospitalResearcher(Teachable, Researchable, Medicable):
    def teach(self):
        print("Teaching medical students.")

    def research(self):
        print("Performing medical and academic research.")

    def treat_patients(self):
        print("Treating hospital patients.")


# --- Example usage ---
if __name__ == '__main__':
    prof_researcher = ProfessorResearcher()
    fulltime_researcher = FullTimeResearcher()
    prof_hospital_researcher = ProfessorHospitalResearcher()

    print("Professor Researcher:")
    prof_researcher.teach()
    prof_researcher.research()

    print("\nFull-Time Researcher:")
    fulltime_researcher.research()

    print("\nProfessor Hospital Researcher:")
    prof_hospital_researcher.teach()
    prof_hospital_researcher.research()
    prof_hospital_researcher.treat_patients()
