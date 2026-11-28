# notes i collected for each class (from net + sir notes + packet labels)
# not perfect, just enough for project demo

RECOMMENDATIONS = {}

RECOMMENDATIONS["Cashew anthracnose"] = {
    "category": "disease",
    "pesticide": "Mancozeb or Carbendazim",
    "treatments": [
        "spray mancozeb/carbendazim - check dose on packet",
        "cut infected twigs and burn them",
    ],
    "care_steps": [
        "dont water from top in rainy days",
        "clean knife before next tree",
        "look once a week in rains",
    ],
}

RECOMMENDATIONS["Cashew gumosis"] = {
    "category": "disease",
    "pesticide": "Copper oxychloride, Bordeaux mixture also ok",
    "treatments": [
        "apply copper stuff on trunk spots",
        "scrape bad bark then put paste",
        "give manure so tree stays strong",
        "remove branch if its too bad",
    ],
    "care_steps": [
        "dont hit trunk with tools",
        "water should not stay near roots",
    ],
}

# healthy ones mostly same message
RECOMMENDATIONS["Cashew healthy"] = {
    "category": "healthy",
    "pesticide": "none",
    "treatments": ["no need to spray"],
    "care_steps": ["normal check is enough", "water if soil is dry"],
}

RECOMMENDATIONS["Cashew leaf miner"] = {
    "category": "pest",
    "pesticide": "neem oil (try first) / Chlorantraniliprole",
    "treatments": [
        "neem spray first",
        "if still coming then chlorantraniliprole",
    ],
    "care_steps": [
        "throw mined leaves",
        "less nitrogen",
        "yellow sticky trap optional",
        "check new flush leaves",
    ],
}

RECOMMENDATIONS["Cashew red rust"] = {
    "category": "disease",
    "pesticide": "Sulfur / Hexaconazole",
    "treatments": ["spray sulfur early", "remove bad leaves"],
    "care_steps": [
        "prune for air",
        "humid weather = check more",
    ],
}

RECOMMENDATIONS["Cassava bacterial blight"] = {
    "category": "disease",
    "pesticide": "Copper oxychloride / Streptocycline",
    "treatments": [
        "use clean cuttings only!!",
        "copper spray if available",
        "pull infected plants out",
    ],
    "care_steps": [
        "wash tools",
        "space plants a bit",
    ],
}

RECOMMENDATIONS["Cassava brown spot"] = {
    "category": "disease",
    "pesticide": "Mancozeb",
    "treatments": [
        "mancozeb when spots start",
        "remove lower bad leaves",
    ],
    "care_steps": [
        "rotate field next season",
        "leaves shouldnt stay wet at night",
        "potash is useful",
    ],
}

RECOMMENDATIONS["Cassava green mite"] = {
    "category": "pest",
    "pesticide": "Abamectin / Spiromesifen",
    "treatments": ["miticide if mites are many"],
    "care_steps": [
        "check under young leaves",
        "water in dry time",
        "dont overspray random chemicals",
    ],
}

RECOMMENDATIONS["Cassava healthy"] = {
    "category": "healthy",
    "pesticide": "none",
    "treatments": ["nothing"],
    "care_steps": ["still watch for mosaic/mites", "good planting stick"],
}

RECOMMENDATIONS["Cassava mosaic"] = {
    "category": "disease",
    # virus cant be cured by spray, only vector control
    "pesticide": "Imidacloprid (whitefly) - virus no cure",
    "treatments": [
        "clean planting material",
        "kill whitefly",
        "remove sick plants early",
    ],
    "care_steps": [
        "resistant variety better",
        "dont take infected sticks to other field",
    ],
}

RECOMMENDATIONS["Maize fall armyworm"] = {
    "category": "pest",
    "pesticide": "Emamectin benzoate / Spinosad",
    "treatments": [
        "bt spray when worms small",
        "emamectin or spinosad if damage high",
        "pheromone trap for moths (optional)",
    ],
    "care_steps": [
        "hand pick if small field",
        "clear old stalks",
    ],
}

RECOMMENDATIONS["Maize grasshoper"] = {
    "category": "pest",
    "pesticide": "Lambda-cyhalothrin / Malathion",
    "treatments": [
        "spray when many grasshoppers",
        "bait also works sometimes",
    ],
    "care_steps": ["clear border weeds", "check field edges first"],
}

RECOMMENDATIONS["Maize healthy"] = {
    "category": "healthy",
    "pesticide": "none",
    "treatments": ["ok, no spray"],
    "care_steps": ["watch armyworm", "normal npk"],
}

RECOMMENDATIONS["Maize leaf beetle"] = {
    "category": "pest",
    "pesticide": "Imidacloprid / Carbaryl",
    "treatments": [
        "spray if leaves eaten a lot",
        "seed treatment in bad areas",
    ],
    "care_steps": [
        "check vegetative stage",
        "remove trash after harvest",
        "early sowing helps sometimes",
    ],
}

RECOMMENDATIONS["Maize leaf blight"] = {
    "category": "disease",
    "pesticide": "Mancozeb / Azoxystrobin",
    "treatments": ["fungicide when lesions come", "resistant hybrid next time"],
    "care_steps": [
        "plough residue",
        "dont plant too close",
    ],
}

RECOMMENDATIONS["Maize leaf spot"] = {
    "category": "disease",
    "pesticide": "Mancozeb / Pyraclostrobin",
    "treatments": [
        "spray in humid weather if spots show",
        "remove lower infected leaves",
    ],
    "care_steps": ["drainage", "crop rotation", "less nitrogen"],
}

RECOMMENDATIONS["Maize streak virus"] = {
    "category": "disease",
    "pesticide": "Imidacloprid (leafhopper)",
    "treatments": [
        "control leafhopper",
        "tolerant hybrid",
        "rogue? i mean remove infected plants early",
    ],
    "care_steps": [
        "avoid late sowing",
        "remove volunteer maize nearby",
    ],
}

RECOMMENDATIONS["Tomato healthy"] = {
    "category": "healthy",
    "pesticide": "none",
    "treatments": ["no treatment"],
    "care_steps": ["stake plants", "watch blight/curl"],
}

RECOMMENDATIONS["Tomato leaf blight"] = {
    "category": "disease",
    "pesticide": "Chlorothalonil / Mancozeb",
    "treatments": [
        "fungicide spray",
        "remove lower infected leaves",
        "stake + prune",
    ],
    "care_steps": [
        "water at base only",
        "dont repeat tomato same plot every year",
    ],
}

RECOMMENDATIONS["Tomato leaf curl"] = {
    "category": "disease",
    "pesticide": "Imidacloprid / Thiamethoxam",
    "treatments": [
        "whitefly control important",
        "remove badly curled plants",
    ],
    "care_steps": [
        "yellow sticky traps",
        "clean tools",
        "resistant seed if available",
    ],
}

RECOMMENDATIONS["Tomato septoria leaf spot"] = {
    "category": "disease",
    "pesticide": "Chlorothalonil / copper oxychloride",
    "treatments": [
        "spray as per pack",
        "mulch + stake so mud doesnt splash",
        "pluck spotted lower leaves",
    ],
    "care_steps": [
        "no overhead watering",
        "give spacing",
    ],
}

RECOMMENDATIONS["Tomato verticulium wilt"] = {
    "category": "disease",
    "pesticide": "no chemical really works - resistant variety",
    "treatments": [
        "use resistant tomato next season",
        "solarize soil if possible (summer)",
    ],
    "care_steps": [
        "rotate crop",
        "pull wilted plants and throw away",
        "dont move that soil around",
    ],
}

# just in case model returns plain healthy
RECOMMENDATIONS["healthy"] = {
    "category": "healthy",
    "pesticide": "none",
    "treatments": ["no spray"],
    "care_steps": ["keep checking", "normal care"],
}


# tiny helpers for unknown labels in advice.py
PEST_KEYWORDS = ["mite", "beetle", "worm", "grasshoper", "miner"]
DISEASE_KEYWORDS = ["blight", "spot", "rust", "mosaic", "curl", "wilt", "bacterial", "virus"]
