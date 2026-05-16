"""
meal_library.py
---------------
Static meal database used by the diet plan generator.
Each meal declares which dietary preferences it is suitable for and its cuisine.
"""
from dataclasses import dataclass


SUPPORTED_CUISINES = ["International", "Indian", "Mediterranean", "Italian", "Asian", "American", "Mexican"]


@dataclass
class MealOption:
    id: str
    name: str
    description: str
    calories: int
    protein_g: float
    carbs_g: float
    fat_g: float
    ingredients: list[str]
    meal_type: str          # breakfast | lunch | dinner | snack
    suitable_for: list[str] # dietary preferences that can have this meal
    cuisine: str            # one of SUPPORTED_CUISINES


# ── BREAKFASTS (target 280–450 kcal) ──────────────────────────────────────────

BREAKFASTS: list[MealOption] = [
    MealOption("b01","Oatmeal with Berries & Almonds","Rolled oats topped with fresh mixed berries and sliced almonds",
               350,10,55,9,["rolled oats","mixed berries","almonds","honey","almond milk"],
               "breakfast",["vegan","vegetarian","pescatarian","omnivore","mediterranean"],"International"),
    MealOption("b02","Greek Yogurt Parfait","Creamy Greek yogurt layered with granola and seasonal fruits",
               380,22,48,8,["Greek yogurt","granola","strawberries","blueberries","honey"],
               "breakfast",["vegetarian","pescatarian","omnivore","mediterranean"],"Mediterranean"),
    MealOption("b03","Avocado Toast with Poached Egg","Sourdough toast topped with smashed avocado and a perfectly poached egg",
               420,18,38,22,["sourdough bread","avocado","eggs","lemon juice","chilli flakes","sea salt"],
               "breakfast",["vegetarian","pescatarian","omnivore"],"International"),
    MealOption("b04","Scrambled Eggs with Spinach","Fluffy scrambled eggs sautéed with baby spinach and cherry tomatoes",
               340,22,8,24,["eggs","baby spinach","cherry tomatoes","olive oil","salt","pepper"],
               "breakfast",["vegetarian","pescatarian","omnivore","keto","paleo"],"International"),
    MealOption("b05","Chia Pudding with Mango","Creamy chia seed pudding with fresh mango and toasted coconut",
               310,8,42,12,["chia seeds","coconut milk","mango","vanilla extract","maple syrup"],
               "breakfast",["vegan","vegetarian","pescatarian","omnivore"],"International"),
    MealOption("b06","Smoked Salmon Bagel","Toasted whole wheat bagel with cream cheese, smoked salmon and capers",
               430,24,44,16,["whole wheat bagel","cream cheese","smoked salmon","capers","red onion","dill"],
               "breakfast",["pescatarian","omnivore","mediterranean"],"International"),
    MealOption("b07","Keto Egg Muffins","Baked egg cups with cheddar cheese, bell peppers and turkey bacon",
               310,24,4,22,["eggs","cheddar cheese","bell peppers","turkey bacon","chives"],
               "breakfast",["keto","omnivore"],"American"),
    MealOption("b08","Sweet Potato & Egg Hash","Sautéed sweet potato cubes with eggs and herbs",
               360,18,38,14,["sweet potato","eggs","red onion","bell peppers","coconut oil","paprika"],
               "breakfast",["paleo","omnivore","vegetarian"],"American"),
    MealOption("b09","Smoothie Bowl","Acai and banana smoothie base topped with granola and fresh fruits",
               320,8,58,7,["acai","banana","almond milk","granola","kiwi","coconut flakes"],
               "breakfast",["vegan","vegetarian","pescatarian","omnivore"],"International"),
    MealOption("b10","Almond Butter Banana Toast","Multigrain toast spread with almond butter and sliced banana",
               390,12,52,16,["multigrain bread","almond butter","banana","cinnamon","honey"],
               "breakfast",["vegan","vegetarian","pescatarian","omnivore"],"American"),
    MealOption("b11","Protein Pancakes","Fluffy oat and cottage cheese pancakes with fresh berries",
               420,28,46,10,["oats","cottage cheese","eggs","baking powder","blueberries","maple syrup"],
               "breakfast",["vegetarian","pescatarian","omnivore"],"American"),
    MealOption("b12","Whole Grain Porridge with Dates","Warming porridge made with whole grains, medjool dates and walnuts",
               360,10,58,10,["whole grain oats","medjool dates","walnuts","cinnamon","oat milk"],
               "breakfast",["vegan","vegetarian","pescatarian","omnivore","mediterranean"],"International"),
    MealOption("b13","Veggie Omelette","Three-egg omelette with mushrooms, peppers and goat cheese",
               360,26,8,24,["eggs","mushrooms","red pepper","goat cheese","spinach","olive oil"],
               "breakfast",["vegetarian","pescatarian","omnivore","keto","mediterranean"],"Mediterranean"),
    MealOption("b14","Cottage Cheese Bowl","Cottage cheese with fresh pineapple, walnuts and a drizzle of honey",
               290,22,28,8,["cottage cheese","pineapple","walnuts","honey","mint"],
               "breakfast",["vegetarian","pescatarian","omnivore"],"International"),
    MealOption("b15","Breakfast Burrito","Whole wheat tortilla filled with black beans, eggs, salsa and avocado",
               460,22,52,18,["whole wheat tortilla","black beans","eggs","salsa","avocado","cheddar"],
               "breakfast",["vegetarian","pescatarian","omnivore"],"Mexican"),
]


# ── LUNCHES (target 450–650 kcal) ─────────────────────────────────────────────

LUNCHES: list[MealOption] = [
    MealOption("l01","Grilled Chicken Caesar Salad","Classic Caesar with grilled chicken breast, croutons and parmesan",
               490,40,22,26,["chicken breast","romaine lettuce","parmesan","croutons","Caesar dressing","lemon"],
               "lunch",["omnivore","paleo"],"Italian"),
    MealOption("l02","Lentil & Vegetable Soup","Hearty red lentil soup with carrots, celery and warm spices, served with bread",
               520,24,72,8,["red lentils","carrots","celery","onion","cumin","turmeric","whole wheat bread"],
               "lunch",["vegan","vegetarian","pescatarian","omnivore","mediterranean"],"Mediterranean"),
    MealOption("l03","Tuna Niçoise Salad","Classic French salad with tuna, green beans, olives and hard-boiled eggs",
               500,38,26,24,["tuna","green beans","black olives","eggs","cherry tomatoes","Dijon dressing"],
               "lunch",["pescatarian","omnivore","mediterranean"],"Mediterranean"),
    MealOption("l04","Quinoa Buddha Bowl","Quinoa topped with roasted chickpeas, avocado, roasted vegetables and tahini",
               560,20,68,20,["quinoa","chickpeas","sweet potato","avocado","kale","tahini","lemon"],
               "lunch",["vegan","vegetarian","pescatarian","omnivore","mediterranean"],"International"),
    MealOption("l05","Turkey & Avocado Wrap","Whole wheat wrap with turkey, avocado, lettuce and mustard",
               580,38,44,22,["whole wheat wrap","turkey breast","avocado","lettuce","tomato","mustard"],
               "lunch",["omnivore","paleo"],"American"),
    MealOption("l06","Mediterranean Chickpea Salad","Fresh salad with chickpeas, cucumber, tomato, feta and herbs",
               460,18,52,18,["chickpeas","cucumber","tomato","feta","red onion","parsley","olive oil","lemon"],
               "lunch",["vegetarian","omnivore","mediterranean"],"Mediterranean"),
    MealOption("l07","Grilled Salmon Bowl","Grilled salmon fillet over mixed greens with quinoa and lemon dressing",
               540,42,32,22,["salmon","quinoa","mixed greens","cucumber","avocado","lemon dressing"],
               "lunch",["pescatarian","omnivore","mediterranean","paleo","keto"],"International"),
    MealOption("l08","Keto Chicken Lettuce Wraps","Spiced chicken with avocado, salsa and shredded cheese in lettuce cups",
               450,36,8,30,["chicken breast","butter lettuce","avocado","salsa","cheddar","cumin"],
               "lunch",["keto","omnivore","paleo"],"American"),
    MealOption("l09","Veggie Burger Bowl","Plant-based burger patty over sweet potato wedges and mixed salad",
               620,22,72,24,["plant-based patty","sweet potato","mixed greens","tomato","red onion","tahini"],
               "lunch",["vegan","vegetarian"],"American"),
    MealOption("l10","Shrimp & Bok Choy Stir-Fry","Garlic butter shrimp with bok choy, served over cauliflower rice",
               480,38,12,28,["shrimp","bok choy","cauliflower rice","garlic","ginger","sesame oil","soy sauce"],
               "lunch",["pescatarian","omnivore","keto","paleo"],"Asian"),
    MealOption("l11","Greek Salad with Pita","Traditional Greek salad with warm pita bread",
               440,14,48,20,["cucumber","tomato","feta","kalamata olives","red onion","pita","olive oil"],
               "lunch",["vegetarian","mediterranean"],"Mediterranean"),
    MealOption("l12","Brown Rice Edamame Bowl","Nourishing bowl with brown rice, edamame, shredded carrots and miso dressing",
               560,20,80,12,["brown rice","edamame","carrots","cucumber","nori","miso dressing","sesame"],
               "lunch",["vegan","vegetarian","pescatarian","omnivore"],"Asian"),
    MealOption("l13","Chicken Tikka Wrap","Spiced chicken tikka in a warm flatbread with mint yogurt and salad",
               600,42,56,16,["chicken breast","flatbread","tikka marinade","yogurt","lettuce","tomato","mint"],
               "lunch",["omnivore"],"Indian"),
    MealOption("l14","Caprese Pasta","Penne pasta with fresh mozzarella, cherry tomatoes and basil pesto",
               580,22,70,22,["penne","fresh mozzarella","cherry tomatoes","basil pesto","olive oil","parmesan"],
               "lunch",["vegetarian","mediterranean"],"Italian"),
    MealOption("l15","Black Bean Tacos","Soft corn tortillas with spiced black beans, guacamole and mango salsa",
               540,18,72,18,["corn tortillas","black beans","guacamole","mango","red cabbage","lime","coriander"],
               "lunch",["vegan","vegetarian"],"Mexican"),
]


# ── DINNERS (target 400–600 kcal) ─────────────────────────────────────────────

DINNERS: list[MealOption] = [
    MealOption("d01","Grilled Salmon with Asparagus & Quinoa","Pan-seared salmon over fluffy quinoa with lemon-roasted asparagus",
               520,42,36,20,["salmon fillet","quinoa","asparagus","lemon","olive oil","dill","garlic"],
               "dinner",["pescatarian","omnivore","mediterranean","paleo"],"Mediterranean"),
    MealOption("d02","Chicken Stir-Fry with Brown Rice","Tender chicken strips with colourful vegetables in garlic-ginger sauce",
               560,44,52,14,["chicken breast","brown rice","broccoli","bell peppers","snap peas","soy sauce","ginger"],
               "dinner",["omnivore","paleo"],"Asian"),
    MealOption("d03","Chickpea & Spinach Curry","Fragrant chickpea curry with baby spinach served over basmati rice",
               580,20,82,14,["chickpeas","spinach","basmati rice","tomatoes","coconut milk","cumin","turmeric","garam masala"],
               "dinner",["vegan","vegetarian","mediterranean"],"Indian"),
    MealOption("d04","Grilled Beef Tenderloin with Roasted Vegetables","Lean beef with herb-roasted Mediterranean vegetables",
               540,44,18,30,["beef tenderloin","zucchini","bell peppers","cherry tomatoes","rosemary","olive oil","garlic"],
               "dinner",["omnivore","paleo","keto"],"Mediterranean"),
    MealOption("d05","Mushroom & Spinach Pasta","Tagliatelle with sautéed mushrooms, spinach and parmesan cream sauce",
               520,18,68,18,["tagliatelle","portobello mushrooms","spinach","parmesan","cream","garlic","thyme"],
               "dinner",["vegetarian","mediterranean"],"Italian"),
    MealOption("d06","Baked Cod with Mediterranean Vegetables","Flaky cod with olives, capers, tomatoes and fresh herbs",
               460,40,24,18,["cod fillet","cherry tomatoes","olives","capers","zucchini","lemon","olive oil","basil"],
               "dinner",["pescatarian","omnivore","mediterranean","paleo"],"Mediterranean"),
    MealOption("d07","Lamb Kofta with Tabbouleh","Spiced lamb skewers served with herb-packed tabbouleh and hummus",
               580,38,36,28,["lamb mince","bulgur wheat","parsley","mint","tomato","cucumber","hummus","cumin"],
               "dinner",["omnivore","mediterranean"],"Mediterranean"),
    MealOption("d08","Tofu & Vegetable Stir-Fry","Crispy tofu with broccoli, snap peas and sesame-ginger sauce over rice",
               480,24,58,16,["firm tofu","broccoli","snap peas","jasmine rice","sesame oil","soy sauce","ginger","garlic"],
               "dinner",["vegan","vegetarian"],"Asian"),
    MealOption("d09","Keto Beef & Broccoli","Tender beef strips with broccoli in a rich soy-sesame sauce, no rice",
               500,44,12,32,["beef sirloin","broccoli","sesame oil","soy sauce","garlic","ginger","xanthan gum"],
               "dinner",["keto","omnivore"],"Asian"),
    MealOption("d10","Sea Bass with Olives & Capers","Pan-seared Mediterranean sea bass with a tangy olive and caper sauce",
               480,40,12,28,["sea bass","kalamata olives","capers","cherry tomatoes","white wine","parsley","olive oil"],
               "dinner",["pescatarian","omnivore","mediterranean","paleo","keto"],"Mediterranean"),
    MealOption("d11","Red Lentil Dal with Naan","Comforting spiced lentil dal with warm garlic naan bread",
               560,22,78,12,["red lentils","naan","tomatoes","onion","garlic","ginger","turmeric","cumin","coriander"],
               "dinner",["vegan","vegetarian"],"Indian"),
    MealOption("d12","Chicken & Vegetable Soup","Light but hearty chicken soup with seasonal vegetables and herbs",
               420,36,28,14,["chicken breast","carrots","celery","zucchini","leek","thyme","bay leaves","chicken stock"],
               "dinner",["omnivore","paleo","keto"],"International"),
    MealOption("d13","Shrimp & Avocado Salad","Chilled shrimp over mixed greens with avocado, mango and lime dressing",
               440,36,22,24,["shrimp","avocado","mango","mixed greens","cherry tomatoes","lime","coriander","olive oil"],
               "dinner",["pescatarian","omnivore","keto","paleo"],"International"),
    MealOption("d14","Paneer Butter Masala","Creamy tomato-based paneer curry served with basmati rice",
               620,28,62,28,["paneer","basmati rice","tomato passata","cream","butter","cardamom","garam masala","fenugreek"],
               "dinner",["vegetarian"],"Indian"),
    MealOption("d15","Turkey Meatballs with Zucchini Noodles","Herb turkey meatballs over spiralised zucchini in marinara sauce",
               480,40,20,26,["turkey mince","zucchini","marinara sauce","garlic","basil","parmesan","olive oil"],
               "dinner",["omnivore","paleo","keto"],"Italian"),
]


# ── SNACKS (target 100–200 kcal) ──────────────────────────────────────────────

SNACKS: list[MealOption] = [
    MealOption("s01","Apple with Almond Butter","Sliced apple with two tablespoons of natural almond butter",
               190,5,26,9,["apple","almond butter"],
               "snack",["vegan","vegetarian","pescatarian","omnivore","paleo","mediterranean"],"International"),
    MealOption("s02","Greek Yogurt with Honey","Plain Greek yogurt drizzled with raw honey",
               160,14,20,2,["Greek yogurt","honey"],
               "snack",["vegetarian","pescatarian","omnivore","mediterranean"],"Mediterranean"),
    MealOption("s03","Mixed Nuts & Dried Fruit","A handful of mixed nuts with raisins and dried cranberries",
               200,5,20,12,["almonds","cashews","walnuts","raisins","dried cranberries"],
               "snack",["vegan","vegetarian","pescatarian","omnivore","paleo","mediterranean"],"International"),
    MealOption("s04","Hummus & Vegetable Sticks","Creamy hummus served with carrot, celery and cucumber sticks",
               160,6,20,7,["hummus","carrot","celery","cucumber"],
               "snack",["vegan","vegetarian","pescatarian","omnivore","mediterranean"],"Mediterranean"),
    MealOption("s05","Avocado with Sea Salt","Half an avocado seasoned with sea salt and lemon juice",
               160,2,8,14,["avocado","sea salt","lemon juice"],
               "snack",["vegan","vegetarian","pescatarian","omnivore","keto","paleo"],"International"),
    MealOption("s06","Boiled Eggs","Two hard-boiled eggs with a pinch of salt",
               140,12,1,10,["eggs","salt"],
               "snack",["vegetarian","pescatarian","omnivore","keto","paleo"],"International"),
    MealOption("s07","Roasted Chickpeas","Crispy oven-roasted chickpeas with smoked paprika",
               170,8,26,4,["chickpeas","olive oil","smoked paprika","sea salt"],
               "snack",["vegan","vegetarian","pescatarian","omnivore","mediterranean"],"Mediterranean"),
    MealOption("s08","Celery & Cream Cheese","Celery sticks with herb cream cheese dip",
               110,4,4,9,["celery","cream cheese","chives"],
               "snack",["vegetarian","keto"],"American"),
    MealOption("s09","Keto Fat Bombs","Coconut oil and almond butter fat bombs rolled in dark chocolate",
               160,4,4,15,["coconut oil","almond butter","dark chocolate","vanilla extract"],
               "snack",["keto","vegan","vegetarian"],"International"),
    MealOption("s10","Fresh Fruit Salad","Seasonal fruits tossed with mint and a squeeze of lime",
               120,2,28,1,["watermelon","mango","pineapple","mint","lime juice"],
               "snack",["vegan","vegetarian","pescatarian","omnivore","mediterranean"],"International"),
]


ALL_MEALS: list[MealOption] = BREAKFASTS + LUNCHES + DINNERS + SNACKS
