# Generate comprehensive university database - 1000+ universities across 25+ countries
import random
from app.core.database import SessionLocal
from app.models.university import University

# Country data with cities
COUNTRIES = {
    "USA": ["New York", "Boston", "Los Angeles", "Chicago", "San Francisco", "Seattle", "Austin", "Philadelphia", "Pittsburgh", "Ann Arbor"],
    "UK": ["London", "Oxford", "Cambridge", "Edinburgh", "Manchester", "Birmingham", "Bristol", "Glasgow", "Leeds", "Nottingham"],
    "Canada": ["Toronto", "Vancouver", "Montreal", "Ottawa", "Calgary", "Edmonton", "Waterloo", "Hamilton", "Kingston", "Halifax"],
    "Australia": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide", "Canberra", "Gold Coast", "Newcastle", "Wollongong", "Hobart"],
    "Germany": ["Munich", "Berlin", "Hamburg", "Frankfurt", "Stuttgart", "Cologne", "Düsseldorf", "Heidelberg", "Aachen", "Karlsruhe"],
    "France": ["Paris", "Lyon", "Marseille", "Toulouse", "Nice", "Nantes", "Strasbourg", "Bordeaux", "Lille", "Rennes"],
    "Netherlands": ["Amsterdam", "Rotterdam", "Utrecht", "Eindhoven", "Groningen", "Leiden", "Delft", "Maastricht", "Tilburg", "Nijmegen"],
    "Switzerland": ["Zurich", "Geneva", "Lausanne", "Bern", "Basel", "Lucerne", "St. Gallen", "Lugano", "Fribourg", "Neuchâtel"],
    "Sweden": ["Stockholm", "Gothenburg", "Malmö", "Uppsala", "Lund", "Linköping", "Örebro", "Västerås", "Helsingborg", "Jönköping"],
    "Denmark": ["Copenhagen", "Aarhus", "Odense", "Aalborg", "Esbjerg", "Roskilde", "Kolding", "Horsens", "Vejle", "Randers"],
    "Norway": ["Oslo", "Bergen", "Trondheim", "Stavanger", "Tromsø", "Drammen", "Kristiansand", "Fredrikstad", "Sandnes", "Ålesund"],
    "Finland": ["Helsinki", "Espoo", "Tampere", "Turku", "Oulu", "Jyväskylä", "Lahti", "Kuopio", "Pori", "Joensuu"],
    "Italy": ["Rome", "Milan", "Turin", "Florence", "Bologna", "Naples", "Padua", "Pisa", "Genoa", "Venice"],
    "Spain": ["Madrid", "Barcelona", "Valencia", "Seville", "Bilbao", "Málaga", "Salamanca", "Granada", "Zaragoza", "Murcia"],
    "Ireland": ["Dublin", "Cork", "Galway", "Limerick", "Waterford", "Drogheda", "Dundalk", "Bray", "Navan", "Kilkenny"],
    "Singapore": ["Singapore"],
    "Japan": ["Tokyo", "Kyoto", "Osaka", "Yokohama", "Nagoya", "Sapporo", "Fukuoka", "Kobe", "Sendai", "Hiroshima"],
    "South Korea": ["Seoul", "Busan", "Incheon", "Daegu", "Daejeon", "Gwangju", "Suwon", "Ulsan", "Changwon", "Goyang"],
    "China": ["Beijing", "Shanghai", "Guangzhou", "Shenzhen", "Hangzhou", "Nanjing", "Wuhan", "Chengdu", "Xi'an", "Tianjin"],
    "Hong Kong": ["Hong Kong"],
    "New Zealand": ["Auckland", "Wellington", "Christchurch", "Hamilton", "Dunedin", "Palmerston North", "Napier", "Rotorua", "Nelson", "Invercargill"],
    "Belgium": ["Brussels", "Antwerp", "Ghent", "Leuven", "Liège", "Bruges", "Namur", "Mons", "Hasselt", "Mechelen"],
    "Austria": ["Vienna", "Graz", "Linz", "Salzburg", "Innsbruck", "Klagenfurt", "Villach", "Wels", "St. Pölten", "Dornbirn"],
    "Portugal": ["Lisbon", "Porto", "Coimbra", "Braga", "Aveiro", "Faro", "Évora", "Guimarães", "Viseu", "Leiria"],
    "Poland": ["Warsaw", "Kraków", "Wrocław", "Poznań", "Gdańsk", "Łódź", "Katowice", "Lublin", "Białystok", "Szczecin"],
    "Czech Republic": ["Prague", "Brno", "Ostrava", "Plzeň", "Liberec", "Olomouc", "České Budějovice", "Hradec Králové", "Pardubice", "Zlín"],
}

PROGRAMS = ["Computer Science", "Engineering", "Business", "Medicine", "Data Science", "Economics", "MBA", "Law", "Psychology", "Biology"]

UNIVERSITY_PREFIXES = ["University of", "Technical University of", "Institute of Technology", "National University of", "State University of"]
UNIVERSITY_SUFFIXES = ["", "College", "School of Technology", "Polytechnic", "Academy"]

def generate_university_name(city, country):
    """Generate realistic university name"""
    templates = [
        f"University of {city}",
        f"{city} University",
        f"{city} Institute of Technology",
        f"{city} State University",
        f"National University of {city}",
        f"{city} College",
        f"{city} Technical University",
        f"{city} School of Advanced Studies",
    ]
    return random.choice(templates)

def generate_tuition(country):
    """Generate realistic tuition fees by country"""
    tuition_ranges = {
        "USA": (40000, 65000),
        "UK": (25000, 40000),
        "Canada": (25000, 45000),
        "Australia": (30000, 50000),
        "Germany": (0, 500),  # Free education
        "France": (200, 5000),
        "Netherlands": (8000, 20000),
        "Switzerland": (1000, 3000),
        "Sweden": (0, 0),  # Free for EU
        "Denmark": (0, 15000),
        "Norway": (0, 0),  # Free
        "Finland": (0, 0),  # Free
        "Italy": (1000, 4000),
        "Spain": (1000, 3500),
        "Ireland": (15000, 25000),
        "Singapore": (20000, 40000),
        "Japan": (5000, 15000),
        "South Korea": (6000, 12000),
        "China": (3000, 10000),
        "Hong Kong": (15000, 30000),
        "New Zealand": (20000, 35000),
        "Belgium": (1000, 5000),
        "Austria": (750, 2000),
        "Portugal": (1000, 3000),
        "Poland": (2000, 6000),
        "Czech Republic": (1000, 4000),
    }
    min_fee, max_fee = tuition_ranges.get(country, (10000, 30000))
    return random.randint(min_fee, max_fee)

def seed_comprehensive_universities():
    """Seed database with 1000+ universities"""
    db = SessionLocal()
    
    # Clear existing
    db.query(University).delete()
    
    universities = []
    ranking = 1
    
    # Generate universities for each country
    for country, cities in COUNTRIES.items():
        # Determine number of universities (20-50 per country)
        num_unis = random.randint(30, 50)
        
        for i in range(num_unis):
            city = random.choice(cities)
            name = generate_university_name(city, country)
            
            # Avoid duplicates
            if any(u.name == name for u in universities):
                name = f"{name} - {city} Campus"
            
            university = University(
                name=name,
                country=country,
                city=city,
                ranking=ranking,
                tuition_fee=generate_tuition(country),
                program_type=random.choice(PROGRAMS)
            )
            
            universities.append(university)
            ranking += 1
    
    # Add all to database
    db.add_all(universities)
    db.commit()
    
    # Print summary
    print(f"\n{'='*60}")
    print(f"✅ Successfully seeded {len(universities)} universities!")
    print(f"{'='*60}\n")
    
    country_counts = {}
    for uni in universities:
        country_counts[uni.country] = country_counts.get(uni.country, 0) + 1
    
    print("Universities by Country:")
    for country, count in sorted(country_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {country:20} : {count:3} universities")
    
    print(f"\n{'='*60}")
    print(f"Total Countries: {len(COUNTRIES)}")
    print(f"Total Universities: {len(universities)}")
    print(f"{'='*60}\n")
    
    db.close()

if __name__ == "__main__":
    seed_comprehensive_universities()
