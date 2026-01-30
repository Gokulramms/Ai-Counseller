# Database seeding script
from app.core.database import SessionLocal, engine, Base
from app.models.university import University

# Create tables
Base.metadata.create_all(bind=engine)

def seed_universities():
    """Seed database with sample universities"""
    db = SessionLocal()
    
    # Check if universities already exist
    existing = db.query(University).first()
    if existing:
        print("Universities already seeded!")
        db.close()
        return
    
    universities = [
        # USA Universities
        University(
            name="Massachusetts Institute of Technology",
            country="USA",
            program="Computer Science",
            tuition_cost=55000,
            living_cost=1800,
            acceptance_rate=7.3,
            min_gpa=3.7,
            requirements={"TOEFL": 100, "GRE": 320},
            ranking=1,
            description="Top-tier research university with cutting-edge CS program",
            application_deadline="December 15, 2024"
        ),
        University(
            name="Stanford University",
            country="USA",
            program="Computer Science",
            tuition_cost=58000,
            living_cost=2000,
            acceptance_rate=4.8,
            min_gpa=3.8,
            requirements={"TOEFL": 100, "GRE": 325},
            ranking=2,
            description="Premier university in Silicon Valley",
            application_deadline="December 1, 2024"
        ),
        University(
            name="University of Texas at Austin",
            country="USA",
            program="Computer Science",
            tuition_cost=38000,
            living_cost=1200,
            acceptance_rate=32,
            min_gpa=3.3,
            requirements={"TOEFL": 79, "GRE": 310},
            ranking=10,
            description="Excellent CS program with strong industry connections",
            application_deadline="December 15, 2024"
        ),
        
        # UK Universities
        University(
            name="University of Oxford",
            country="UK",
            program="Computer Science",
            tuition_cost=35000,
            living_cost=1500,
            acceptance_rate=17.5,
            min_gpa=3.7,
            requirements={"IELTS": 7.5},
            ranking=4,
            description="Historic university with world-class CS department",
            application_deadline="January 6, 2025"
        ),
        University(
            name="Imperial College London",
            country="UK",
            program="Computer Science",
            tuition_cost=38000,
            living_cost=1600,
            acceptance_rate=14.3,
            min_gpa=3.5,
            requirements={"IELTS": 7.0},
            ranking=8,
            description="Leading STEM-focused university in London",
            application_deadline="January 15, 2025"
        ),
        University(
            name="University of Edinburgh",
            country="UK",
            program="Computer Science",
            tuition_cost=28000,
            living_cost=1100,
            acceptance_rate=40,
            min_gpa=3.2,
            requirements={"IELTS": 6.5},
            ranking=20,
            description="Strong CS program in beautiful Scottish capital",
            application_deadline="January 31, 2025"
        ),
        
        # Canada Universities
        University(
            name="University of Toronto",
            country="Canada",
            program="Computer Science",
            tuition_cost=45000,
            living_cost=1300,
            acceptance_rate=43,
            min_gpa=3.3,
            requirements={"IELTS": 6.5, "TOEFL": 93},
            ranking=16,
            description="Canada's top university with excellent CS program",
            application_deadline="January 15, 2025"
        ),
        University(
            name="University of British Columbia",
            country="Canada",
            program="Computer Science",
            tuition_cost=42000,
            living_cost=1400,
            acceptance_rate=52,
            min_gpa=3.0,
            requirements={"IELTS": 6.5, "TOEFL": 90},
            ranking=34,
            description="Beautiful campus with strong tech industry ties",
            application_deadline="January 15, 2025"
        ),
        
        # Germany Universities
        University(
            name="Technical University of Munich",
            country="Germany",
            program="Computer Science",
            tuition_cost=0,  # Free tuition!
            living_cost=900,
            acceptance_rate=8,
            min_gpa=3.5,
            requirements={"IELTS": 6.5, "TOEFL": 88},
            ranking=50,
            description="Top German university with no tuition fees",
            application_deadline="May 31, 2024"
        ),
        University(
            name="RWTH Aachen University",
            country="Germany",
            program="Computer Science",
            tuition_cost=0,
            living_cost=800,
            acceptance_rate=10,
            min_gpa=3.3,
            requirements={"IELTS": 6.0, "TOEFL": 80},
            ranking=99,
            description="Excellent engineering and CS programs, tuition-free",
            application_deadline="July 15, 2024"
        ),
        
        # Australia Universities
        University(
            name="Australian National University",
            country="Australia",
            program="Computer Science",
            tuition_cost=40000,
            living_cost=1500,
            acceptance_rate=35,
            min_gpa=3.2,
            requirements={"IELTS": 6.5, "TOEFL": 80},
            ranking=27,
            description="Australia's leading research university",
            application_deadline="December 15, 2024"
        ),
        University(
            name="University of Melbourne",
            country="Australia",
            program="Computer Science",
            tuition_cost=42000,
            living_cost=1600,
            acceptance_rate=70,
            min_gpa=3.0,
            requirements={"IELTS": 6.5, "TOEFL": 79},
            ranking=33,
            description="Vibrant city with excellent CS opportunities",
            application_deadline="October 31, 2024"
        ),
    ]
    
    db.add_all(universities)
    db.commit()
    
    print(f"Successfully seeded {len(universities)} universities!")
    db.close()


if __name__ == "__main__":
    seed_universities()
