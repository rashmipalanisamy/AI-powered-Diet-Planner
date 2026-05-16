"""
nutrition_knowledge.py
----------------------
Static knowledge base for the RAG chat assistant.
Entries are embedded once by the seed script and stored in MongoDB Atlas
with vector embeddings for semantic retrieval via $vectorSearch.
"""
from dataclasses import dataclass


@dataclass
class KnowledgeEntry:
    id: str
    title: str
    content: str
    category: str  # bmi | macros | goals | diet_types | meal_tips | calories


NUTRITION_KNOWLEDGE: list[KnowledgeEntry] = [

    # ── BMI ──────────────────────────────────────────────────────────────────
    KnowledgeEntry(
        "k01", "What is BMI?",
        "Body Mass Index (BMI) is a numerical value calculated from a person's weight and height. "
        "Formula: BMI = weight(kg) / height(m)². It is a simple screening tool used to categorise "
        "individuals into weight ranges that may correlate with health risks. BMI is used globally "
        "by healthcare professionals as a quick first-pass indicator of body composition.",
        "bmi",
    ),
    KnowledgeEntry(
        "k02", "BMI Categories and Ranges",
        "BMI is classified into four main categories: Underweight (BMI below 18.5), Normal weight "
        "(18.5–24.9), Overweight (25–29.9), and Obese (30 and above). These ranges apply to adults "
        "aged 18–65. A BMI in the normal range (18.5–24.9) is generally associated with the best "
        "health outcomes. Ranges may vary slightly by ethnicity.",
        "bmi",
    ),
    KnowledgeEntry(
        "k03", "Underweight: Risks and Recommendations",
        "A BMI below 18.5 indicates underweight status, which can cause fatigue, weakened immune "
        "function, nutrient deficiencies, bone density loss, and hormonal imbalances. Recommended "
        "approach: increase calorie intake by 300–500 kcal/day through nutrient-dense foods (nuts, "
        "avocados, whole grains, lean proteins). Eat 5–6 smaller meals daily. Include resistance "
        "training to build lean muscle mass, not just fat.",
        "bmi",
    ),
    KnowledgeEntry(
        "k04", "Overweight and Obesity: Health Risks",
        "A BMI of 25+ is associated with increased risk of type 2 diabetes, cardiovascular disease, "
        "hypertension, joint problems, sleep apnoea, and certain cancers. Obese individuals (BMI 30+) "
        "face compounding risks. Even a 5–10% reduction in body weight can significantly improve "
        "metabolic markers, blood pressure, insulin sensitivity, and joint pain.",
        "bmi",
    ),
    KnowledgeEntry(
        "k05", "BMI Limitations",
        "BMI does not distinguish between muscle mass and fat mass — muscular athletes may have a "
        "high BMI while being healthy. It also doesn't account for fat distribution (visceral vs "
        "subcutaneous fat), age, sex, or ethnicity. For example, Asian populations face metabolic "
        "risks at lower BMI thresholds. Waist circumference (>80 cm women, >94 cm men) and body "
        "fat percentage are better supplementary indicators.",
        "bmi",
    ),

    # ── MACRONUTRIENTS ────────────────────────────────────────────────────────
    KnowledgeEntry(
        "k06", "Macronutrients Overview",
        "Macronutrients are the three main nutrients that provide energy: protein (4 kcal/g), "
        "carbohydrates (4 kcal/g), and fats (9 kcal/g). A balanced diet typically consists of "
        "10–35% calories from protein, 45–65% from carbohydrates, and 20–35% from fats. "
        "The optimal balance depends on individual goals, activity level, and dietary preference.",
        "macros",
    ),
    KnowledgeEntry(
        "k07", "Protein: Role and Requirements",
        "Protein is essential for muscle repair and growth, immune function, enzyme production, "
        "hormone synthesis, and satiety. Recommendations: 0.8g/kg for sedentary adults, 1.2–1.6g/kg "
        "for moderately active individuals, and 1.6–2.2g/kg for those building muscle or doing "
        "intense exercise. Best sources: chicken, fish, eggs, dairy, legumes, tofu, tempeh, "
        "Greek yogurt, and protein shakes.",
        "macros",
    ),
    KnowledgeEntry(
        "k08", "Carbohydrates: Fuel and Function",
        "Carbohydrates are the body's primary energy source, especially for the brain and during "
        "exercise. Complex carbs (whole grains, oats, sweet potato, legumes) provide sustained "
        "energy and fibre. Simple carbs (sugar, white bread, fruit juice) spike blood sugar quickly. "
        "Aim for 45–65% of calories from carbs, prioritising high-fibre, low-glycaemic-index "
        "options for stable energy and weight management.",
        "macros",
    ),
    KnowledgeEntry(
        "k09", "Dietary Fats: Types and Benefits",
        "Not all fats are equal. Unsaturated fats (olive oil, avocados, nuts, fatty fish) support "
        "heart health and hormone production. Saturated fats (butter, red meat, coconut oil) should "
        "be limited to under 10% of total calories. Trans fats (partially hydrogenated oils) should "
        "be avoided entirely. Fat is essential for absorbing fat-soluble vitamins (A, D, E, K) and "
        "supporting brain health. Aim for 20–35% of calories from fat.",
        "macros",
    ),
    KnowledgeEntry(
        "k10", "Dietary Fibre: Importance and Sources",
        "Fibre supports digestive health, lowers cholesterol, regulates blood sugar, and increases "
        "satiety, making it crucial for weight management. Recommended intake: 25g/day for women, "
        "38g/day for men. Best sources: vegetables, fruits, legumes (lentils, chickpeas), whole "
        "grains, nuts, and seeds. Soluble fibre (oats, apples, beans) lowers LDL cholesterol; "
        "insoluble fibre (wheat bran, most vegetables) aids bowel regularity.",
        "macros",
    ),
    KnowledgeEntry(
        "k11", "Hydration and Water Intake",
        "Water supports metabolism, nutrient transport, temperature regulation, joint lubrication, "
        "and appetite control. General recommendation: 2–3 litres (8–12 cups) per day, adjusted "
        "for activity level, climate, and body size. Drinking 500 ml of water before meals can "
        "reduce calorie intake by up to 13%. Signs of dehydration: dark urine, fatigue, headaches, "
        "and reduced performance. Herbal teas and water-rich foods also contribute.",
        "macros",
    ),

    # ── GOALS ─────────────────────────────────────────────────────────────────
    KnowledgeEntry(
        "k12", "Weight Loss: Strategies and Tips",
        "Sustainable weight loss requires a calorie deficit of approximately 500 kcal/day to lose "
        "0.5kg (1 lb) per week. Key strategies: increase protein intake (improves satiety), eat "
        "high-volume low-calorie foods (vegetables, fruit, broth-based soups), reduce processed "
        "foods and added sugars, stay hydrated, and combine diet with 150–300 min/week of moderate "
        "aerobic exercise. Avoid crash diets which cause muscle loss and metabolic slowdown.",
        "goals",
    ),
    KnowledgeEntry(
        "k13", "Muscle Building: Nutrition Strategy",
        "Building muscle requires a calorie surplus of 200–400 kcal/day and high protein intake "
        "(1.6–2.2g/kg body weight). Distribute protein evenly across 3–5 meals. Include a "
        "post-workout meal within 2 hours (protein + carbs, e.g. chicken + rice, or Greek yogurt + "
        "granola). Resistance training 3–5 days/week with progressive overload is essential. "
        "Adequate sleep (7–9 hours) is critical for muscle repair and growth hormone secretion.",
        "goals",
    ),
    KnowledgeEntry(
        "k14", "Weight Maintenance: Staying Balanced",
        "Maintaining weight means matching calorie intake to Total Daily Energy Expenditure (TDEE). "
        "Focus on sustainable habits: eating mostly whole foods, regular exercise, mindful portions, "
        "and stress management (cortisol promotes fat storage). Weigh yourself weekly (not daily) to "
        "track trends. The 80/20 rule — eating healthily 80% of the time and allowing flexibility "
        "20% — helps prevent burnout and promotes long-term adherence.",
        "goals",
    ),
    KnowledgeEntry(
        "k15", "Improving Endurance: Fuelling Performance",
        "Endurance athletes need higher carbohydrate intake: 5–7g/kg for moderate, 6–10g/kg for "
        "intense training. Pre-workout (2–3 hrs before): complex carbs + moderate protein. During "
        "sessions over 60 min: 30–60g carbs/hour (energy gels, bananas, sports drinks). "
        "Post-workout (within 30–60 min): protein + carbs for recovery. Replace electrolytes "
        "(sodium, potassium, magnesium) lost through sweat, especially in hot conditions.",
        "goals",
    ),
    KnowledgeEntry(
        "k16", "Body Recomposition: Losing Fat and Building Muscle",
        "Body recomposition (losing fat while gaining muscle simultaneously) is most achievable for "
        "beginners, those returning from a break, and overweight individuals. Requirements: high "
        "protein (1.6–2.2g/kg), maintenance or slight calorie deficit, consistent resistance "
        "training, and patience. Progress is slower than dedicated cutting or bulking phases but "
        "results in improved body composition without extreme dietary swings.",
        "goals",
    ),

    # ── DIET TYPES ────────────────────────────────────────────────────────────
    KnowledgeEntry(
        "k17", "Mediterranean Diet",
        "The Mediterranean diet emphasises whole grains, fruits, vegetables, legumes, nuts, olive "
        "oil, and fish, with moderate poultry and dairy and limited red meat and sweets. It is "
        "consistently ranked as one of the healthiest diets — strongly linked to reduced "
        "cardiovascular disease, type 2 diabetes risk, and inflammation. High in healthy "
        "unsaturated fats, antioxidants, and fibre. Suitable for pescatarians and omnivores.",
        "diet_types",
    ),
    KnowledgeEntry(
        "k18", "Ketogenic (Keto) Diet",
        "The keto diet is very high-fat, moderate-protein, and very low-carbohydrate: typically "
        "70% fat, 25% protein, 5% carbs (under 20–50g carbs/day). It induces ketosis — where the "
        "body burns fat for fuel instead of glucose. Benefits: rapid initial weight loss, reduced "
        "hunger, improved insulin sensitivity. Downsides: 'keto flu' in first 1–2 weeks, "
        "restrictive, difficult to sustain, may raise LDL in some people. Best for metabolic "
        "syndrome or those who prefer high-fat eating.",
        "diet_types",
    ),
    KnowledgeEntry(
        "k19", "Vegan Diet",
        "A vegan diet excludes all animal products: meat, fish, dairy, eggs, and honey. Rich in "
        "fruits, vegetables, legumes, whole grains, nuts, and seeds. Benefits: lower risk of heart "
        "disease, type 2 diabetes, and some cancers. Requires attention to: vitamin B12 "
        "(supplement essential), iron (pair with vitamin C for absorption), zinc, calcium, "
        "omega-3 fatty acids (algae oil supplement), and vitamin D. A well-planned vegan diet "
        "supports all health and fitness goals.",
        "diet_types",
    ),
    KnowledgeEntry(
        "k20", "Vegetarian Diet",
        "Vegetarian diets exclude meat and fish but may include dairy and/or eggs. "
        "Lacto-ovo vegetarians include both; lacto exclude eggs; ovo exclude dairy. Good protein "
        "sources: eggs, dairy, legumes, tofu, tempeh, seitan, and edamame. Benefits similar to "
        "vegan but with fewer nutrient gaps. Watch: iron (lentils, spinach + vitamin C), zinc "
        "(legumes, nuts, seeds), and omega-3 (walnuts, flaxseed, algae oil).",
        "diet_types",
    ),
    KnowledgeEntry(
        "k21", "Paleo Diet",
        "The paleo diet mimics presumed pre-agricultural eating: whole foods including lean meats, "
        "fish, eggs, vegetables, fruits, nuts, and seeds. Excludes: grains, legumes, dairy, refined "
        "sugar, and processed foods. Rich in protein, fibre, and micronutrients; eliminates most "
        "processed foods naturally. Benefits: improved blood sugar, reduced inflammation. "
        "Limitations: excludes nutritious foods (legumes, whole grains), can be expensive, and "
        "lacks long-term research versus Mediterranean diet.",
        "diet_types",
    ),
    KnowledgeEntry(
        "k22", "Pescatarian Diet",
        "Pescatarians eat fish and seafood but no other meat. Combines the benefits of a plant-based "
        "diet with the protein, omega-3 fatty acids (EPA and DHA), iodine, and vitamin D from "
        "seafood. Omega-3s from fatty fish (salmon, mackerel, sardines) strongly support heart and "
        "brain health. Aim for at least 2 portions of oily fish per week. An excellent middle-ground "
        "for those reducing meat while maintaining easy access to complete protein.",
        "diet_types",
    ),
    KnowledgeEntry(
        "k23", "Omnivore Diet",
        "An omnivore diet includes both plant and animal foods, providing the widest nutrient "
        "variety. Key is balance: fill half the plate with vegetables and fruits, a quarter with "
        "lean protein, and a quarter with whole grains. Limit processed meats, refined carbohydrates, "
        "and added sugars. Aim to limit red meat to 1–2 portions per week. An omnivore diet fully "
        "supports all fitness goals when built around mostly whole, minimally processed foods.",
        "diet_types",
    ),

    # ── MEAL TIPS ─────────────────────────────────────────────────────────────
    KnowledgeEntry(
        "k24", "The Importance of Breakfast",
        "Breakfast breaks the overnight fast and kick-starts metabolism. Research shows breakfast "
        "eaters tend to have better concentration, more stable blood sugar throughout the day, and "
        "less overeating at later meals. An ideal breakfast includes protein + complex carbs + "
        "healthy fat (e.g., eggs on wholegrain toast with avocado; oatmeal with Greek yogurt and "
        "nuts). Those who skip breakfast should ensure their total daily nutrition is adequate.",
        "meal_tips",
    ),
    KnowledgeEntry(
        "k25", "Meal Timing and Pre/Post Workout Nutrition",
        "Eat 2–3 hours before exercise: complex carbs + moderate protein (rice + chicken). If "
        "exercising within 30–60 min: a light snack (banana + peanut butter). Within 30 min after "
        "intense exercise: protein + carbs to initiate muscle repair (protein shake + fruit; Greek "
        "yogurt + granola). For general health, 3–4 meals evenly spaced prevents extreme hunger "
        "and stabilises energy levels throughout the day.",
        "meal_tips",
    ),
    KnowledgeEntry(
        "k26", "Portion Control Strategies",
        "Effective portion control strategies: use smaller plates (reduces portions by ~20%), fill "
        "half the plate with vegetables, weigh portions initially to calibrate visual estimates, "
        "eat slowly (the brain takes 20 min to register fullness), avoid eating from the package, "
        "and pre-portion snacks. The hand method: protein = 1 palm, carbs = 1 cupped hand, "
        "fat = 1 thumb, vegetables = 2 fists. Avoid distracted eating (TV/phone) which increases "
        "intake by up to 25%.",
        "meal_tips",
    ),
    KnowledgeEntry(
        "k27", "Mindful Eating",
        "Mindful eating means paying full attention to the eating experience without judgement. "
        "Practices: eat without screens, chew thoroughly (20–30 chews per bite), put utensils "
        "down between bites, rate hunger on a 1–10 scale and stop at 7, identify emotional vs "
        "physical hunger. Research shows mindful eating reduces binge eating, improves digestion, "
        "and increases meal satisfaction — leading to better long-term diet adherence.",
        "meal_tips",
    ),

    # ── CALORIES ──────────────────────────────────────────────────────────────
    KnowledgeEntry(
        "k28", "Understanding Calories",
        "A calorie (kcal) is a unit of energy from food. All macronutrients provide energy: "
        "protein and carbohydrates provide 4 kcal/g, fat provides 9 kcal/g, and alcohol provides "
        "7 kcal/g. The body uses calories for basal metabolism (60–70% of total expenditure), "
        "physical activity (15–30%), and digestion (10%). Consuming more calories than burned leads "
        "to fat storage; consuming fewer mobilises fat for energy.",
        "calories",
    ),
    KnowledgeEntry(
        "k29", "BMR and TDEE Explained",
        "Basal Metabolic Rate (BMR) is the energy your body needs at complete rest to maintain "
        "vital functions — breathing, circulation, cell repair. It is calculated using the "
        "Mifflin-St Jeor equation. Total Daily Energy Expenditure (TDEE) = BMR × activity "
        "multiplier (1.2 sedentary → 1.9 extra active). TDEE represents your total daily calorie "
        "needs. Eating at TDEE maintains weight; below TDEE causes loss; above TDEE causes gain.",
        "calories",
    ),
    KnowledgeEntry(
        "k30", "Calorie Deficit and Surplus for Goals",
        "A calorie deficit of 500 kcal/day produces approximately 0.5kg weight loss per week "
        "(since 1 lb ≈ 3,500 kcal). A deficit of 1,000 kcal/day is the practical maximum; larger "
        "deficits risk muscle loss and metabolic adaptation. For lean muscle gain, a surplus of "
        "200–300 kcal/day is recommended, minimising fat gain. Very large surpluses ('dirty "
        "bulking') add mostly fat and complicate the subsequent cutting phase.",
        "calories",
    ),
]
