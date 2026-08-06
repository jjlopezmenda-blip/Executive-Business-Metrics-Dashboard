import pandas as pd

# List of dictionaries containing the historical figure data
data = [
    {"Name": "Abraham Lincoln", "Location": "Springfield, Illinois", "Occupation": "Lawyer and President"},
    {"Name": "Albert Einstein", "Location": "Princeton, New Jersey", "Occupation": "Physicist"},
    {"Name": "Amelia Earhart", "Location": "Atchison, Kansas", "Occupation": "Aviator"},
    {"Name": "Abraham Lincoln", "Location": "Washington, D.C.", "Occupation": "Politician"},
    {"Name": "Benjamin Franklin", "Location": "Philadelphia, Pennsylvania", "Occupation": "Inventor and Statesman"},
    {"Name": "Charles Darwin", "Location": "Downe, England", "Occupation": "Naturalist"},
    {"Name": "Cleopatra", "Location": "Alexandria, Egypt", "Occupation": "Queen"},
    {"Name": "Coco Chanel", "Location": "Paris, France", "Occupation": "Fashion Designer"},
    {"Name": "Daniel Boone", "Location": "Frankfort, Kentucky", "Occupation": "Pioneer"},
    {"Name": "Davy Crockett", "Location": "Lawrenceburg, Tennessee", "Occupation": "Frontiersman"},
    {"Name": "Eleanor Roosevelt", "Location": "Hyde Park, New York", "Occupation": "Diplomat"},
    {"Name": "Elvis Presley", "Location": "Memphis, Tennessee", "Occupation": "Musician"},
    {"Name": "Ernest Hemingway", "Location": "Key West, Florida", "Occupation": "Author"},
    {"Name": "Florence Nightingale", "Location": "London, England", "Occupation": "Nurse"},
    {"Name": "Frida Kahlo", "Location": "Coyoacán, Mexico", "Occupation": "Painter"},
    {"Name": "George Washington", "Location": "Mount Vernon, Virginia", "Occupation": "General and President"},
    {"Name": "Harriet Tubman", "Location": "Auburn, New York", "Occupation": "Abolitionist"},
    {"Name": "J.R.R. Tolkien", "Location": "Oxford, England", "Occupation": "Professor and Author"},
    {"Name": "Jane Austen", "Location": "Chawton, England", "Occupation": "Author"},
    {"Name": "Joan of Arc", "Location": "Domrémy, France", "Occupation": "Military Leader"},
    {"Name": "Jonas Salk", "Location": "La Jolla, California", "Occupation": "Medical Researcher"},
    {"Name": "Leonardo da Vinci", "Location": "Florence, Italy", "Occupation": "Artist and Inventor"},
    {"Name": "Mahatma Gandhi", "Location": "Porbandar, India", "Occupation": "Activist"},
    {"Name": "Marie Curie", "Location": "Paris, France", "Occupation": "Physicist and Chemist"},
    {"Name": "Mark Twain", "Location": "Hartford, Connecticut", "Occupation": "Author"},
    {"Name": "Martin Luther King Jr.", "Location": "Atlanta, Georgia", "Occupation": "Minister and Activist"},
    {"Name": "Nikola Tesla", "Location": "New York City, New York", "Occupation": "Inventor and Engineer"},
    {"Name": "Pablo Picasso", "Location": "Málaga, Spain", "Occupation": "Artist"},
    {"Name": "Rosa Parks", "Location": "Detroit, Michigan", "Occupation": "Civil Rights Activist"},
    {"Name": "Vincent van Gogh", "Location": "Arles, France", "Occupation": "Painter"}
]

# Convert standard Python list into a Pandas DataFrame
df = pd.DataFrame(data)


# Display the DataFrame
print(df)