import sqlite3

conn = sqlite3.connect("tourist_places.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS places")

cursor.execute("""
CREATE TABLE places(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    city TEXT,
    description TEXT,
    rating TEXT,
    map_link TEXT
)
""")

places = [

("Marina Beach","Chennai","Famous beach in Chennai","4.8","https://maps.google.com/?q=Marina+Beach"),
("Kapaleeshwarar Temple","Chennai","Ancient temple in Chennai","4.7","https://maps.google.com/?q=Kapaleeshwarar+Temple"),
("Government Museum","Chennai","Historical museum","4.5","https://maps.google.com/?q=Government+Museum+Chennai"),
("Guindy National Park","Chennai","National park inside city","4.4","https://maps.google.com/?q=Guindy+National+Park"),

("Ooty Lake","Ooty","Beautiful lake for boating","4.8","https://maps.google.com/?q=Ooty+Lake"),
("Doddabetta Peak","Ooty","Highest peak in Nilgiris","4.9","https://maps.google.com/?q=Doddabetta+Peak"),
("Rose Garden","Ooty","Colorful flower garden","4.7","https://maps.google.com/?q=Rose+Garden+Ooty"),

("Meenakshi Temple","Madurai","Famous temple in Madurai","4.9","https://maps.google.com/?q=Meenakshi+Temple"),
("Thirumalai Nayakkar Mahal","Madurai","Historic palace","4.6","https://maps.google.com/?q=Thirumalai+Nayakkar+Mahal"),

("Kanyakumari Beach","Kanyakumari","Southern tip of India","4.8","https://maps.google.com/?q=Kanyakumari+Beach"),
("Vivekananda Rock Memorial","Kanyakumari","Historic monument","4.9","https://maps.google.com/?q=Vivekananda+Rock+Memorial"),

("Mysore Palace","Mysore","Royal palace","4.9","https://maps.google.com/?q=Mysore+Palace"),
("Brindavan Gardens","Mysore","Famous gardens","4.7","https://maps.google.com/?q=Brindavan+Gardens"),

("India Gate","Delhi","War memorial","4.8","https://maps.google.com/?q=India+Gate"),
("Red Fort","Delhi","Historic fort","4.7","https://maps.google.com/?q=Red+Fort"),

("Taj Mahal","Agra","One of the Seven Wonders","5.0","https://maps.google.com/?q=Taj+Mahal"),

("Charminar","Hyderabad","Historic monument","4.8","https://maps.google.com/?q=Charminar"),
("Golconda Fort","Hyderabad","Ancient fort","4.7","https://maps.google.com/?q=Golconda+Fort"),

("Gateway of India","Mumbai","Iconic monument","4.8","https://maps.google.com/?q=Gateway+of+India"),
("Marine Drive","Mumbai","Popular seaside road","4.8","https://maps.google.com/?q=Marine+Drive"),

("Golden Temple","Amritsar","Holy Sikh shrine","5.0","https://maps.google.com/?q=Golden+Temple"),

("Hawa Mahal","Jaipur","Palace of Winds","4.8","https://maps.google.com/?q=Hawa+Mahal"),
("Amber Fort","Jaipur","Historic fort","4.8","https://maps.google.com/?q=Amber+Fort"),

("Baga Beach","Goa","Popular beach destination","4.7","https://maps.google.com/?q=Baga+Beach"),
("Calangute Beach","Goa","Famous beach in Goa","4.7","https://maps.google.com/?q=Calangute+Beach")
]

cursor.executemany(
    "INSERT INTO places(name,city,description,rating,map_link) VALUES(?,?,?,?,?)",
    places
)

conn.commit()
conn.close()

print("Database Updated Successfully!")