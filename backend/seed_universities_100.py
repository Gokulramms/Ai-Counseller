# Seed database with 100 universities across 5 countries
from app.core.database import SessionLocal
from app.models.university import University

def seed_universities():
    db = SessionLocal()
    
    # Clear existing universities
    db.query(University).delete()
    
    universities = [
        # USA (20 universities)
        University(name="Massachusetts Institute of Technology", country="USA", city="Cambridge", ranking=1, tuition_fee=53790, program_type="Computer Science"),
        University(name="Stanford University", country="USA", city="Stanford", ranking=2, tuition_fee=56169, program_type="Engineering"),
        University(name="Harvard University", country="USA", city="Cambridge", ranking=3, tuition_fee=54002, program_type="Business"),
        University(name="California Institute of Technology", country="USA", city="Pasadena", ranking=4, tuition_fee=56394, program_type="Engineering"),
        University(name="University of California Berkeley", country="USA", city="Berkeley", ranking=5, tuition_fee=44007, program_type="Computer Science"),
        University(name="Princeton University", country="USA", city="Princeton", ranking=6, tuition_fee=56010, program_type="Engineering"),
        University(name="Yale University", country="USA", city="New Haven", ranking=7, tuition_fee=59950, program_type="Business"),
        University(name="Columbia University", country="USA", city="New York", ranking=8, tuition_fee=63530, program_type="Business"),
        University(name="University of Chicago", country="USA", city="Chicago", ranking=9, tuition_fee=60552, program_type="Economics"),
        University(name="University of Pennsylvania", country="USA", city="Philadelphia", ranking=10, tuition_fee=60042, program_type="Business"),
        University(name="Cornell University", country="USA", city="Ithaca", ranking=11, tuition_fee=59316, program_type="Engineering"),
        University(name="Duke University", country="USA", city="Durham", ranking=12, tuition_fee=60435, program_type="Medicine"),
        University(name="Northwestern University", country="USA", city="Evanston", ranking=13, tuition_fee=60276, program_type="Business"),
        University(name="Johns Hopkins University", country="USA", city="Baltimore", ranking=14, tuition_fee=58720, program_type="Medicine"),
        University(name="Carnegie Mellon University", country="USA", city="Pittsburgh", ranking=15, tuition_fee=58924, program_type="Computer Science"),
        University(name="University of Michigan", country="USA", city="Ann Arbor", ranking=16, tuition_fee=51200, program_type="Engineering"),
        University(name="New York University", country="USA", city="New York", ranking=17, tuition_fee=56500, program_type="Business"),
        University(name="University of Southern California", country="USA", city="Los Angeles", ranking=18, tuition_fee=60446, program_type="Engineering"),
        University(name="Georgia Institute of Technology", country="USA", city="Atlanta", ranking=19, tuition_fee=33794, program_type="Computer Science"),
        University(name="University of Texas Austin", country="USA", city="Austin", ranking=20, tuition_fee=40032, program_type="Engineering"),
        
        # UK (20 universities)
        University(name="University of Oxford", country="UK", city="Oxford", ranking=1, tuition_fee=35000, program_type="Business"),
        University(name="University of Cambridge", country="UK", city="Cambridge", ranking=2, tuition_fee=35000, program_type="Engineering"),
        University(name="Imperial College London", country="UK", city="London", ranking=3, tuition_fee=37000, program_type="Engineering"),
        University(name="University College London", country="UK", city="London", ranking=4, tuition_fee=32000, program_type="Computer Science"),
        University(name="London School of Economics", country="UK", city="London", ranking=5, tuition_fee=34000, program_type="Economics"),
        University(name="University of Edinburgh", country="UK", city="Edinburgh", ranking=6, tuition_fee=28000, program_type="Computer Science"),
        University(name="King's College London", country="UK", city="London", ranking=7, tuition_fee=31000, program_type="Medicine"),
        University(name="University of Manchester", country="UK", city="Manchester", ranking=8, tuition_fee=27000, program_type="Engineering"),
        University(name="University of Warwick", country="UK", city="Coventry", ranking=9, tuition_fee=29000, program_type="Business"),
        University(name="University of Bristol", country="UK", city="Bristol", ranking=10, tuition_fee=28000, program_type="Engineering"),
        University(name="University of Glasgow", country="UK", city="Glasgow", ranking=11, tuition_fee=26000, program_type="Medicine"),
        University(name="Durham University", country="UK", city="Durham", ranking=12, tuition_fee=27500, program_type="Business"),
        University(name="University of Birmingham", country="UK", city="Birmingham", ranking=13, tuition_fee=26500, program_type="Engineering"),
        University(name="University of Southampton", country="UK", city="Southampton", ranking=14, tuition_fee=25500, program_type="Computer Science"),
        University(name="University of Leeds", country="UK", city="Leeds", ranking=15, tuition_fee=26000, program_type="Business"),
        University(name="University of Sheffield", country="UK", city="Sheffield", ranking=16, tuition_fee=25000, program_type="Engineering"),
        University(name="University of Nottingham", country="UK", city="Nottingham", ranking=17, tuition_fee=25500, program_type="Computer Science"),
        University(name="Queen Mary University London", country="UK", city="London", ranking=18, tuition_fee=27000, program_type="Medicine"),
        University(name="University of Exeter", country="UK", city="Exeter", ranking=19, tuition_fee=26500, program_type="Business"),
        University(name="University of York", country="UK", city="York", ranking=20, tuition_fee=25000, program_type="Computer Science"),
        
        # Canada (20 universities)
        University(name="University of Toronto", country="Canada", city="Toronto", ranking=1, tuition_fee=45690, program_type="Computer Science"),
        University(name="University of British Columbia", country="Canada", city="Vancouver", ranking=2, tuition_fee=42000, program_type="Engineering"),
        University(name="McGill University", country="Canada", city="Montreal", ranking=3, tuition_fee=40000, program_type="Medicine"),
        University(name="McMaster University", country="Canada", city="Hamilton", ranking=4, tuition_fee=38000, program_type="Engineering"),
        University(name="University of Alberta", country="Canada", city="Edmonton", ranking=5, tuition_fee=35000, program_type="Computer Science"),
        University(name="University of Montreal", country="Canada", city="Montreal", ranking=6, tuition_fee=32000, program_type="Business"),
        University(name="University of Waterloo", country="Canada", city="Waterloo", ranking=7, tuition_fee=40000, program_type="Computer Science"),
        University(name="Western University", country="Canada", city="London", ranking=8, tuition_fee=36000, program_type="Business"),
        University(name="University of Calgary", country="Canada", city="Calgary", ranking=9, tuition_fee=34000, program_type="Engineering"),
        University(name="Queen's University", country="Canada", city="Kingston", ranking=10, tuition_fee=37000, program_type="Business"),
        University(name="Simon Fraser University", country="Canada", city="Burnaby", ranking=11, tuition_fee=33000, program_type="Computer Science"),
        University(name="Dalhousie University", country="Canada", city="Halifax", ranking=12, tuition_fee=31000, program_type="Medicine"),
        University(name="University of Ottawa", country="Canada", city="Ottawa", ranking=13, tuition_fee=32000, program_type="Engineering"),
        University(name="University of Victoria", country="Canada", city="Victoria", ranking=14, tuition_fee=30000, program_type="Computer Science"),
        University(name="York University", country="Canada", city="Toronto", ranking=15, tuition_fee=31000, program_type="Business"),
        University(name="Carleton University", country="Canada", city="Ottawa", ranking=16, tuition_fee=29000, program_type="Engineering"),
        University(name="University of Saskatchewan", country="Canada", city="Saskatoon", ranking=17, tuition_fee=28000, program_type="Engineering"),
        University(name="University of Manitoba", country="Canada", city="Winnipeg", ranking=18, tuition_fee=27000, program_type="Computer Science"),
        University(name="Concordia University", country="Canada", city="Montreal", ranking=19, tuition_fee=30000, program_type="Business"),
        University(name="Ryerson University", country="Canada", city="Toronto", ranking=20, tuition_fee=29000, program_type="Engineering"),
        
        # Australia (20 universities)
        University(name="Australian National University", country="Australia", city="Canberra", ranking=1, tuition_fee=45000, program_type="Computer Science"),
        University(name="University of Melbourne", country="Australia", city="Melbourne", ranking=2, tuition_fee=44000, program_type="Business"),
        University(name="University of Sydney", country="Australia", city="Sydney", ranking=3, tuition_fee=46000, program_type="Engineering"),
        University(name="University of New South Wales", country="Australia", city="Sydney", ranking=4, tuition_fee=45000, program_type="Computer Science"),
        University(name="University of Queensland", country="Australia", city="Brisbane", ranking=5, tuition_fee=42000, program_type="Medicine"),
        University(name="Monash University", country="Australia", city="Melbourne", ranking=6, tuition_fee=43000, program_type="Engineering"),
        University(name="University of Western Australia", country="Australia", city="Perth", ranking=7, tuition_fee=40000, program_type="Business"),
        University(name="University of Adelaide", country="Australia", city="Adelaide", ranking=8, tuition_fee=41000, program_type="Engineering"),
        University(name="University of Technology Sydney", country="Australia", city="Sydney", ranking=9, tuition_fee=40000, program_type="Computer Science"),
        University(name="RMIT University", country="Australia", city="Melbourne", ranking=10, tuition_fee=38000, program_type="Engineering"),
        University(name="Queensland University of Technology", country="Australia", city="Brisbane", ranking=11, tuition_fee=37000, program_type="Business"),
        University(name="Curtin University", country="Australia", city="Perth", ranking=12, tuition_fee=36000, program_type="Engineering"),
        University(name="Macquarie University", country="Australia", city="Sydney", ranking=13, tuition_fee=38000, program_type="Business"),
        University(name="University of Newcastle", country="Australia", city="Newcastle", ranking=14, tuition_fee=35000, program_type="Engineering"),
        University(name="University of Wollongong", country="Australia", city="Wollongong", ranking=15, tuition_fee=34000, program_type="Computer Science"),
        University(name="Deakin University", country="Australia", city="Melbourne", ranking=16, tuition_fee=36000, program_type="Business"),
        University(name="Griffith University", country="Australia", city="Brisbane", ranking=17, tuition_fee=35000, program_type="Medicine"),
        University(name="La Trobe University", country="Australia", city="Melbourne", ranking=18, tuition_fee=34000, program_type="Engineering"),
        University(name="Swinburne University", country="Australia", city="Melbourne", ranking=19, tuition_fee=35000, program_type="Computer Science"),
        University(name="University of South Australia", country="Australia", city="Adelaide", ranking=20, tuition_fee=33000, program_type="Business"),
        
        # Germany (20 universities)
        University(name="Technical University of Munich", country="Germany", city="Munich", ranking=1, tuition_fee=0, program_type="Engineering"),
        University(name="Ludwig Maximilian University", country="Germany", city="Munich", ranking=2, tuition_fee=0, program_type="Business"),
        University(name="Heidelberg University", country="Germany", city="Heidelberg", ranking=3, tuition_fee=0, program_type="Medicine"),
        University(name="Humboldt University Berlin", country="Germany", city="Berlin", ranking=4, tuition_fee=0, program_type="Computer Science"),
        University(name="RWTH Aachen University", country="Germany", city="Aachen", ranking=5, tuition_fee=0, program_type="Engineering"),
        University(name="University of Freiburg", country="Germany", city="Freiburg", ranking=6, tuition_fee=0, program_type="Medicine"),
        University(name="Free University of Berlin", country="Germany", city="Berlin", ranking=7, tuition_fee=0, program_type="Business"),
        University(name="University of Tübingen", country="Germany", city="Tübingen", ranking=8, tuition_fee=0, program_type="Medicine"),
        University(name="University of Göttingen", country="Germany", city="Göttingen", ranking=9, tuition_fee=0, program_type="Engineering"),
        University(name="University of Bonn", country="Germany", city="Bonn", ranking=10, tuition_fee=0, program_type="Computer Science"),
        University(name="University of Mannheim", country="Germany", city="Mannheim", ranking=11, tuition_fee=0, program_type="Business"),
        University(name="Karlsruhe Institute of Technology", country="Germany", city="Karlsruhe", ranking=12, tuition_fee=0, program_type="Engineering"),
        University(name="University of Hamburg", country="Germany", city="Hamburg", ranking=13, tuition_fee=0, program_type="Business"),
        University(name="University of Cologne", country="Germany", city="Cologne", ranking=14, tuition_fee=0, program_type="Economics"),
        University(name="Technical University of Berlin", country="Germany", city="Berlin", ranking=15, tuition_fee=0, program_type="Engineering"),
        University(name="University of Frankfurt", country="Germany", city="Frankfurt", ranking=16, tuition_fee=0, program_type="Business"),
        University(name="University of Stuttgart", country="Germany", city="Stuttgart", ranking=17, tuition_fee=0, program_type="Engineering"),
        University(name="University of Munich", country="Germany", city="Munich", ranking=18, tuition_fee=0, program_type="Computer Science"),
        University(name="University of Erlangen-Nuremberg", country="Germany", city="Erlangen", ranking=19, tuition_fee=0, program_type="Engineering"),
        University(name="University of Düsseldorf", country="Germany", city="Düsseldorf", ranking=20, tuition_fee=0, program_type="Medicine"),
    ]
    
    db.add_all(universities)
    db.commit()
    
    print(f"✅ Successfully seeded {len(universities)} universities!")
    print("Countries: USA (20), UK (20), Canada (20), Australia (20), Germany (20)")
    
    db.close()

if __name__ == "__main__":
    seed_universities()
