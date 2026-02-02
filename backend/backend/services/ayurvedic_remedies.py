"""
Ayurvedic Remedy Service
Provides natural remedies and treatments based on conditions
"""

from typing import Dict, List, Optional


class AyurvedicRemedyService:
    """Service for providing Ayurvedic remedies and recommendations"""
    
    def __init__(self):
        self.remedy_database = self._load_remedy_database()
        self.medicine_remedies = self._load_medicine_remedies()
    
    def _load_remedy_database(self) -> Dict:
        """Load Ayurvedic remedy database"""
        return {
            "skin": {
                "acne": [
                    {
                        "name": "Neem (Azadirachta indica)",
                        "usage": "Apply neem paste or use neem-based face wash daily",
                        "benefits": "Antibacterial, anti-inflammatory properties",
                        "preparation": "Mix neem powder with water to make paste"
                    },
                    {
                        "name": "Turmeric (Curcuma longa)",
                        "usage": "Apply turmeric paste with honey, leave for 15 minutes",
                        "benefits": "Reduces inflammation and prevents bacterial growth",
                        "preparation": "Mix 1 tsp turmeric with 1 tsp honey"
                    },
                    {
                        "name": "Aloe Vera",
                        "usage": "Apply fresh aloe vera gel directly on affected areas",
                        "benefits": "Soothes inflammation and promotes healing",
                        "preparation": "Extract gel from fresh aloe vera leaf"
                    }
                ],
                "dryness": [
                    {
                        "name": "Coconut Oil",
                        "usage": "Apply warm coconut oil before bath and at night",
                        "benefits": "Deep moisturization, maintains skin barrier",
                        "preparation": "Warm pure coconut oil slightly"
                    },
                    {
                        "name": "Ghee (Clarified Butter)",
                        "usage": "Massage with ghee, especially in winter",
                        "benefits": "Nourishes skin deeply, Vata balancing",
                        "preparation": "Use pure, organic ghee"
                    },
                    {
                        "name": "Sesame Oil",
                        "usage": "Apply sesame oil during Abhyanga (oil massage)",
                        "benefits": "Vata pacifying, deeply moisturizing",
                        "preparation": "Warm sesame oil before application"
                    }
                ],
                "eczema": [
                    {
                        "name": "Chandan (Sandalwood)",
                        "usage": "Apply sandalwood paste on affected areas",
                        "benefits": "Cooling, anti-inflammatory",
                        "preparation": "Mix sandalwood powder with rose water"
                    },
                    {
                        "name": "Manjistha (Rubia cordifolia)",
                        "usage": "Take internally and apply externally",
                        "benefits": "Blood purifier, reduces inflammation",
                        "preparation": "Decoction: 1 tsp in 2 cups water, boil"
                    }
                ],
                "hyperpigmentation": [
                    {
                        "name": "Kumkumadi Oil",
                        "usage": "Apply at night, massage gently",
                        "benefits": "Reduces dark spots, evens skin tone",
                        "preparation": "Ready-made oil available"
                    },
                    {
                        "name": "Lemon and Honey",
                        "usage": "Apply mixture, leave for 10 minutes, wash",
                        "benefits": "Natural bleaching, vitamin C",
                        "preparation": "Mix lemon juice with honey (1:1)"
                    }
                ],
                "psoriasis": [
                    {
                        "name": "777 Oil (Wrightia tinctoria)",
                        "usage": "Apply on affected areas, expose to sunlight",
                        "benefits": "Reduces scaling and itching",
                        "preparation": "Standard Ayurvedic oil"
                    },
                    {
                        "name": "Neem and Turmeric",
                        "usage": "Regular application of paste",
                        "benefits": "Blood purifier, anti-inflammatory",
                        "preparation": "Mix equal parts with coconut oil"
                    }
                ],
                "melanoma": [
                    {
                        "name": "Consult Physician Immediately",
                        "usage": "Seek urgent medical care",
                        "benefits": "Early clinical intervention is critical",
                        "preparation": "N/A"
                    }
                ],
                "rosacea": [
                    {
                        "name": "Cooling Face Pack",
                        "usage": "Apply sandalwood and rose water",
                        "benefits": "Reduces redness and Pitta heat",
                        "preparation": "Mix 1 tsp sandalwood powder with rose water"
                    }
                ],
                "vitiligo": [
                    {
                        "name": "Bakuchi Oil",
                        "usage": "Apply on white patches, expose to mild sun",
                        "benefits": "Stimulates melanin production",
                        "preparation": "Consult Vaidya for usage"
                    }
                ],
                "warts": [
                    {
                        "name": "Dugdha (Fig Milk)",
                        "usage": "Apply latex of banyan/fig leaf",
                        "benefits": "Kshara karma (caustic action) to remove warts",
                        "preparation": "Apply drop of white sap directly"
                    }
                ],
                "tinea": [
                    {
                        "name": "Dadrughna Lepa",
                        "usage": "Apply paste of Ringworm bush leaves",
                        "benefits": "Specific for ringworm infection",
                        "preparation": "Grind leaves with vinegar"
                    }
                ],
                 "actinic_keratosis": [
                    {
                        "name": "Aloe Vera & Turmeric",
                        "usage": "Apply gel mixed with turmeric",
                        "benefits": "Soothes sun damaged skin",
                        "preparation": "Fresh aloe gel + pinch of turmeric"
                    }
                ],
                "skincancer": [
                     {
                        "name": "URGENT CONSULTATION REQUIRED",
                        "usage": "Please visit an Oncologist immediately",
                        "benefits": "Ayurveda can support immunity but primary treatment is medical",
                        "preparation": "Do not rely on home remedies"
                    }
                ],
                "benign_tumors": [
                    {
                        "name": "Kanchanara Guggulu",
                        "usage": "Internal supplement",
                        "benefits": "Reduces growths and swellings",
                        "preparation": "Consult Vaidya"
                    }
                ],
                "candidiasis": [
                    {
                        "name": "Neem Water Wash",
                        "usage": "Wash area with neem water",
                        "benefits": "Antifungal and cleansing",
                        "preparation": "Boil neem leaves in water"
                    }
                ],
                "vasculitis": [
                    {
                        "name": "Guduchi (Giloy)",
                        "usage": "Take Giloy juice daily",
                        "benefits": "Immunomodulator, reduces inflammation",
                        "preparation": "Fresh juice or tablet"
                    }
                ],
                "general": [
                    {
                        "name": "Neem & Turmeric Paste",
                        "usage": "Apply to affected skin areas",
                        "benefits": "Antibacterial and skin-healing",
                        "preparation": "Mix powders with water or oil"
                    }
                ]
            },
            "eye": {
                "conjunctivitis": [
                    {
                        "name": "Triphala Eye Wash",
                        "usage": "Wash eyes with Triphala decoction 2-3 times daily",
                        "benefits": "Antibacterial, anti-inflammatory",
                        "preparation": "1 tsp Triphala in 1 cup water, strain after cooling"
                    },
                    {
                        "name": "Rose Water",
                        "usage": "Apply 2-3 drops in each eye",
                        "benefits": "Cooling, soothing, reduces redness",
                        "preparation": "Use pure, organic rose water"
                    }
                ],
                "dry_eyes": [
                    {
                        "name": "Ghee (Nasya)",
                        "usage": "2 drops of ghee in each nostril (Nasya therapy)",
                        "benefits": "Lubricates eyes, Vata balancing",
                        "preparation": "Use medicated ghee or plain ghee"
                    },
                    {
                        "name": "Aloe Vera Eye Drops",
                        "usage": "Diluted aloe vera gel as eye drops",
                        "benefits": "Moisturizing, anti-inflammatory",
                        "preparation": "Dilute fresh aloe gel with distilled water (1:3)"
                    }
                ],
                "jaundice": [
                    {
                        "name": "Punarnava (Boerhavia diffusa)",
                        "usage": "Take decoction 2-3 times daily",
                        "benefits": "Liver support, diuretic",
                        "preparation": "1 tsp powder in 2 cups water, boil"
                    },
                    {
                        "name": "Bhumi Amla (Phyllanthus niruri)",
                        "usage": "Take fresh juice or powder",
                        "benefits": "Liver detoxification, hepatoprotective",
                        "preparation": "Fresh juice: 10-20ml, or 1-2g powder"
                    }
                ],
                "pterygium": [
                    {
                        "name": "Nethrasudha Eye Drops",
                        "usage": "Use 2 drops in each eye morning and evening",
                        "benefits": "Reduces growth and keeps eye lubricated",
                        "preparation": "Available as ready-made Ayurvedic medicine"
                    }
                ],
                "subconjunctival_hemorrhage": [
                    {
                        "name": "Cold Rose Water Compress",
                        "usage": "Apply roses water soaked pads to eyes",
                        "benefits": "Cooling, reduces redness and internal bleeding",
                        "preparation": "Chill rose water, soak cotton pads"
                    }
                ],
                "orbital_cellulitis": [
                    {
                        "name": "Urgent Medical Attention Required",
                        "usage": "Consult Opthalmologist immediately",
                        "benefits": "Clinical intervention is necessary for infections",
                        "preparation": "Hospital visit"
                    }
                ],
                "scleritis": [
                    {
                        "name": "Triphala Ghritha",
                        "usage": "Use as directed by Vaidya",
                        "benefits": "Nourishes eye tissues, reduces deep inflammation",
                        "preparation": "Medicated ghee"
                    }
                ],
                "general": [
                    {
                        "name": "Triphala Eye Wash",
                        "usage": "Wash eyes twice daily",
                        "benefits": "Clarifying and cooling",
                        "preparation": "Cool strained Triphala tea"
                    }
                ]
            },
            "tongue": {
                "white_coating": [
                    {
                        "name": "Tongue Scraping (Jihwa Prakshalana)",
                        "usage": "Scrape tongue daily with copper scraper",
                        "benefits": "Removes Ama (toxins), improves digestion",
                        "preparation": "Use copper tongue scraper, scrape 7-14 times"
                    },
                    {
                        "name": "Triphala",
                        "usage": "Take Triphala powder with warm water at night",
                        "benefits": "Detoxifies, improves digestion",
                        "preparation": "1 tsp Triphala in warm water"
                    }
                ],
                "red_tongue": [
                    {
                        "name": "Coriander & Amla",
                        "usage": "Drink coriander seed water",
                        "benefits": "Cools the system (Pitta balancing) indicated by red tongue",
                        "preparation": "Soak 1 tsp seeds overnight"
                    }
                ],
                "yellow_coating": [
                    {
                        "name": "Amla (Indian Gooseberry)",
                        "usage": "Take Amla juice or powder",
                        "benefits": "Pitta pacifying, cooling",
                        "preparation": "Fresh juice: 20ml, or 1 tsp powder"
                    },
                    {
                        "name": "Coriander Water",
                        "usage": "Drink coriander seed water throughout day",
                        "benefits": "Cooling, Pitta balancing",
                        "preparation": "Soak 1 tsp coriander seeds overnight, drink water"
                    }
                ],
                "oral_candidiasis": [
                    {
                        "name": "Oil Pulling with Coconut Oil",
                        "usage": "Swish 1 tbsp coconut oil for 10-15 mins",
                        "benefits": "Antifungal, removes microbial growth",
                        "preparation": "Use organic virgin coconut oil"
                    },
                    {
                        "name": "Cloves and Turmeric",
                        "usage": "Gargle with turmeric and clove decoction",
                        "benefits": "Natural antimicrobial, reduces white patches",
                        "preparation": "Boil 5 cloves and 1 tsp turmeric in 1 cup water"
                    }
                ],
                "fissured_tongue": [
                    {
                        "name": "Aloe Vera Juice",
                        "usage": "Rinse mouth with aloe juice",
                        "benefits": "Soothes cracks, reduces Vata imbalance",
                        "preparation": "Use fresh aloe vera inner leaf gel"
                    }
                ],
                "atrophic_glossitis": [
                    {
                        "name": "B12 Rich Foods & Gandusha",
                        "usage": "Oil pulling with sesame oil",
                        "benefits": "Nourishes tongue papillae, reduces burning",
                        "preparation": "Warm sesame oil swishing"
                    }
                ],
                "median_romboid_glossitis": [
                    {
                        "name": "Khadiradi Vati",
                        "usage": "Keep in mouth and let it dissolve",
                        "benefits": "Oral antiseptic, helps heal central patches",
                        "preparation": "Traditional Ayurvedic pill"
                    }
                ],
                "phelegmonous": [
                    {
                        "name": "Triphala Guggulu",
                        "usage": "Take internally with warm water",
                        "benefits": "Reduces deep tissue inflammation and infection",
                        "preparation": "1 tablet twice daily"
                    }
                ],
                "general": [
                    {
                        "name": "Tongue Scraping",
                        "usage": "Scrape tongue every morning",
                        "benefits": "Reduces Ama (toxins)",
                        "preparation": "Use copper scraper"
                    }
                ]
            },
            "nail": {
                "brittle_nails": [
                    {
                        "name": "Sesame Oil Massage",
                        "usage": "Massage nails and cuticles with warm sesame oil",
                        "benefits": "Strengthens nails, Vata balancing",
                        "preparation": "Warm pure sesame oil"
                    },
                    {
                        "name": "Amla and Bhringraj",
                        "usage": "Take internally and apply oil",
                        "benefits": "Nourishes hair and nails",
                        "preparation": "Amla powder: 1 tsp, Bhringraj oil: apply externally"
                    }
                ],
                "onychomycosis": [
                    {
                        "name": "Neem Oil & Tea Tree",
                        "usage": "Apply neem oil on affected nails",
                        "benefits": "Potent antifungal (Krimighna) action",
                        "preparation": "Apply pure neem oil 2-3 times daily"
                    },
                    {
                        "name": "Turmeric-Garlic Paste",
                        "usage": "Apply paste on nails",
                        "benefits": "Antifungal, anti-inflammatory",
                        "preparation": "Crush garlic, mix with turmeric and coconut oil"
                    }
                ],
                "psoriasis": [
                    {
                        "name": "Panchatikta Ghrita",
                        "usage": "Internal consumption and external application",
                        "benefits": "Cleanses blood (Rakta shodhana), reduces scaling",
                        "preparation": "Consult Vaidya for dosage"
                    },
                    {
                        "name": "Coconut Oil & Kampillaka",
                        "usage": "Massage nails daily",
                        "benefits": "Reduces dryness and pitting",
                        "preparation": "Mix Kampillaka powder in coconut oil"
                    }
                ],
                "fungal_infection": [
                    {
                        "name": "Neem Oil",
                        "usage": "Apply neem oil on affected nails",
                        "benefits": "Antifungal, antibacterial",
                        "preparation": "Apply pure neem oil 2-3 times daily"
                    },
                    {
                        "name": "Turmeric Paste",
                        "usage": "Apply turmeric paste on nails",
                        "benefits": "Antifungal, anti-inflammatory",
                        "preparation": "Mix turmeric powder with water or coconut oil"
                    }
                ],
                "iron_defficiency_anemia": [
                    {
                        "name": "Dhatri Lauha",
                        "usage": "Take supplement with monitoring",
                        "benefits": "Ayurvedic iron preparation for brittle nails",
                        "preparation": "Consult Ayurvedic Vaidya for dosage"
                    },
                    {
                        "name": "Pomegranate and Beetroot Juice",
                        "usage": "Drink fresh juice daily",
                        "benefits": "Naturally boosts iron levels and nail health",
                        "preparation": "Freshly squeezed"
                    }
                ],
                "distal_onycholysis": [
                    {
                        "name": "Jatyadi Taila",
                        "usage": "Apply to nail beds and under edges",
                        "benefits": "Heals separation and prevents infection",
                        "preparation": "Warm the oil slightly"
                    }
                ],
                "ectodermal": [
                    {
                        "name": "Mahabhringraj Oil",
                        "usage": "Daily application to nails and scalp",
                        "benefits": "Supports growth of ectodermal tissues",
                        "preparation": "Massage gently"
                    }
                ],
                "lichen_planus": [
                    {
                        "name": "Manjisthadi Kwath",
                        "usage": "Take internally as blood purifier",
                        "benefits": "Systemic treatment for inflammatory nail conditions",
                        "preparation": "Decoction: 15ml with equal water"
                    }
                ],
                "general": [
                    {
                        "name": "Sesame Oil Massage",
                        "usage": "Massage nails daily",
                        "benefits": "Strengthens nail bed",
                        "preparation": "Warm sesame oil"
                    }
                ]
            }
        }
    
    def _load_medicine_remedies(self) -> Dict:
        """Load Ayurvedic alternatives for common medicines"""
        return {
            "paracetamol": [
                {
                    "name": "Guduchi (Tinospora cordifolia)",
                    "usage": "Take 1-2g powder with warm water for fever",
                    "benefits": "Natural antipyretic, immune booster",
                    "preparation": "1-2g powder in warm water, 2-3 times daily"
                },
                {
                    "name": "Tulsi (Holy Basil)",
                    "usage": "Drink Tulsi tea for fever and pain",
                    "benefits": "Antipyretic, analgesic properties",
                    "preparation": "Boil 10-15 leaves in 2 cups water, strain"
                }
            ],
            "ibuprofen": [
                {
                    "name": "Shallaki (Boswellia serrata)",
                    "usage": "Take 500mg-1g powder for inflammation",
                    "benefits": "Natural anti-inflammatory, pain relief",
                    "preparation": "500mg-1g powder with warm water, 2 times daily"
                },
                {
                    "name": "Turmeric and Ginger",
                    "usage": "Take turmeric-ginger decoction",
                    "benefits": "Anti-inflammatory, pain relief",
                    "preparation": "1 tsp each in 2 cups water, boil, add honey"
                }
            ],
            "amoxicillin": [
                {
                    "name": "Neem and Turmeric",
                    "usage": "Take neem-turmeric combination",
                    "benefits": "Natural antibacterial, immune support",
                    "preparation": "Neem powder 500mg + Turmeric 500mg, 2 times daily"
                },
                {
                    "name": "Garlic",
                    "usage": "Consume raw garlic or garlic supplements",
                    "benefits": "Natural antibiotic, antimicrobial",
                    "preparation": "2-3 cloves raw garlic daily, or supplements"
                }
            ],
            "citrigen": [
                {
                    "name": "Haridra (Turmeric)",
                    "usage": "Take Haridra Khanda or turmeric milk",
                    "benefits": "Natural antihistamine, anti-allergic",
                    "preparation": "1 tsp Haridra Khanda with warm water"
                },
                {
                    "name": "Tulsi and Black Pepper",
                    "usage": "Drink Tulsi tea with black pepper",
                    "benefits": "Relieves cold and allergy symptoms",
                    "preparation": "Boil 10 Tulsi leaves with 3 black peppers"
                }
            ],
            "saridon": [
                {
                    "name": "Brahmi (Bacopa monnieri)",
                    "usage": "Consuming 1 tsp Brahmi Ghrita or 500mg powder with warm milk",
                    "benefits": "Natural nervine tonic, relieves tension headaches without rebound effects",
                    "preparation": "Mix powder in cup of warm milk and honey. Take twice daily.",
                    "expert_advice": "Ideal for stress-induced headaches. Ensure adequate hydration."
                },
                {
                    "name": "Sandalwood & Peppermint Oil",
                    "usage": "Topical application on temples and forehead",
                    "benefits": "Cooling effect reduces vascular pressure in headaches",
                    "preparation": "Mix 2 drops of peppermint oil with 1 tsp sandalwood paste.",
                    "expert_advice": "Avoid eye contact. Relax in a dark room after application."
                }
            ],
            "zincovit": [
                {
                    "name": "Chyawanprash",
                    "usage": "1 tsp daily with warm milk",
                    "benefits": "Holistic multivitamin and mineral tonic, boosts Ojas (vitality)",
                    "preparation": "Consume directly followed by warm milk.",
                    "expert_advice": "Contains 50+ herbs including Amla, which is the best source of bioavailable Vitamin C."
                }
            ],
            "combiflam": [
                {
                    "name": "Shallaki & Guggulu",
                    "usage": "1 tablet twice daily after meals",
                    "benefits": "Reduces joint and muscle inflammation naturally",
                    "preparation": "Take with warm water.",
                    "expert_advice": "Highly effective for Vata-type inflammatory pains."
                }
            ],
            "becosules": [
                {
                    "name": "Mulethi & Yashtimadhu churna",
                    "usage": "Keep a small piece in mouth for ulcers",
                    "benefits": "Heals mouth ulcers and addresses internal heat (Pitta)",
                    "preparation": "Make a paste with honey and apply on ulcers.",
                    "expert_advice": "Often mouth ulcers are a sign of excess stomach heat."
                }
            ],
            "dolo": [
                {
                    "name": "Maha Sudarshan Vati",
                    "usage": "2 tablets twice daily",
                    "benefits": "Natural fever management, boosts immunity",
                    "preparation": "Take with warm water.",
                    "expert_advice": "The best Ayurvedic alternative for Paracetamol/Dolo."
                }
            ],
            "megatin": [
                {
                    "name": "Ashwagandha & Amalaki Rasayana",
                    "usage": "1 tsp twice daily after meals",
                    "benefits": "Natural multivitamin, restores vitality, reduces fatigue",
                    "preparation": "Mix 1/2 tsp Ashwagandha with 1/2 tsp Amla powder in honey.",
                    "expert_advice": "Amalaki is rich in natural Vitamin C, while Ashwagandha manages stress-induced exhaustion."
                },
                {
                    "name": "Shilajit",
                    "usage": "Pea-sized amount with warm milk",
                    "benefits": "Contains 84+ minerals, natural energy booster",
                    "preparation": "Dissolve in warm milk or water.",
                    "expert_advice": "Excellent for long-term physical and mental stamina."
                }
            ],
            "pan-d": [
                {
                    "name": "Fennel & Coriander Drink",
                    "usage": "Sip throughout the day",
                    "benefits": "Cools the stomach, reduces acid secretion naturally",
                    "preparation": "Boil 1 tsp fennel seeds and 1 tsp coriander seeds in 1L water.",
                    "expert_advice": "Helps manage the root cause of acidity (Pitta aggravation). Matches the anti-emetic property of Domperidone."
                },
                {
                    "name": "Cold Milk (Sita-Ksheera)",
                    "usage": "Small cup of cold milk when feeling a burn",
                    "benefits": "Instant relief from acid reflux and burning sensation",
                    "preparation": "Use organic, cold (not chilled) cow milk.",
                    "expert_advice": "Avoid sugar; it acts as an instant buffer for stomach acid."
                }
            ],
            "zinetac": [
                {
                    "name": "Cold Milk (Sita-Ksheera)",
                    "usage": "Sip small amounts when acidity strikes",
                    "benefits": "Provides immediate alkaline relief to gastric mucosa",
                    "preparation": "Use non-homogenized cold milk with a pinch of Mishri (rock sugar).",
                    "expert_advice": "Acts as a natural buffer, similar to Zinetac's acid-reducing effect."
                }
            ],
            "crocin": [
                {
                    "name": "Maha Sudarshan Churna",
                    "usage": "1/2 tsp with warm water twice daily",
                    "benefits": "Classic Ayurvedic antipyretic for all types of fever",
                    "preparation": "Take with lukewarm water after food.",
                    "expert_advice": "Highly effective for reducing body temperature and bitterness in mouth."
                }
            ],
            "digene": [
                {
                    "name": "Jeera & Ajwain Jal",
                    "usage": "Drink after meals for instant relief from bloating",
                    "benefits": "Natural carminative, balances Samana Vayu",
                    "preparation": "Boil 1 tsp Jeera and 1/2 tsp Ajwain in 2 cups water until halved.",
                    "expert_advice": "Best taken warm. Avoid cold water immediately after meals."
                },
                {
                    "name": "Avipattikar Churna",
                    "usage": "1/2 tsp with warm water before sleep",
                    "benefits": "Ayurvedic standard for hyperacidity and gastritis",
                    "preparation": "Take ready-made churna with plain lukewarm water.",
                    "expert_advice": "Effective for GERD and burning sensation in the chest."
                }
            ],
            "aspirin": [
                {
                    "name": "Arjuna Ksheerapaka",
                    "usage": "Consume daily for long-term cardiac support",
                    "benefits": "Strengthens heart muscles, natural cardiotonic",
                    "preparation": "Boil 5g Arjuna bark powder in 100ml milk and 100ml water until only milk remains.",
                    "expert_advice": "Consult physician before replacing blood thinners. Supports healthy circulation."
                }
            ],
            "metformin": [
                {
                    "name": "Nishamalaki",
                    "usage": "500mg - 1g daily on empty stomach",
                    "benefits": "Specific combination of Turmeric and Amla for sugar management",
                    "preparation": "Mix equal parts of Amla powder and Turmeric powder.",
                    "expert_advice": "Rich in antioxidants, prevents long-term diabetic complications."
                },
                {
                    "name": "Karela-Jamun Juice",
                    "usage": "20-30ml early morning on empty stomach",
                    "benefits": "Natural insulin-mimetic properties, improves pancreatic function",
                    "preparation": "Extract fresh juice or use organic bottled versions.",
                    "expert_advice": "Monitor blood sugar levels regularly as it can cause hypoglycemia if taken with high doses of metformin."
                }
            ],
            "vicks": [
                {
                    "name": "Tulsi-Ginger-Honey Steam",
                    "usage": "Steam inhalation and internal consumption",
                    "benefits": "Clears Kapha from respiratory tracts, antimicrobial",
                    "preparation": "Boil Tulsi leaves and crushed ginger. Inhale steam, then drink the liquid with honey.",
                    "expert_advice": "Excellent for sinus congestion and wet cough."
                }
            ],
            "volini": [
                {
                    "name": "Mahanarayan Oil",
                    "usage": "Warm oil massage on affected area",
                    "benefits": "Classical Ayurvedic treatment for muscle and joint pain",
                    "preparation": "Warm the oil slightly and massage with gentle pressure.",
                    "expert_advice": "Rest after massage for 30 minutes. Avoid direct exposure to cold wind."
                }
            ],
            "limcee": [
                {
                    "name": "Amla (Amalaki)",
                    "usage": "Eat fresh Amla or take 1 tsp Amla powder",
                    "benefits": "Richest natural source of Vitamin C, boosts immunity",
                    "preparation": "Squeeze fresh Amla or take powder with honey.",
                    "expert_advice": "Amla is superior as it also contains bioflavonoids for better absorption."
                }
            ],
            "shelcal": [
                {
                    "name": "Drumstick (Moringa) Leaves",
                    "usage": "Incorporate soup or powder in diet",
                    "benefits": "High calcium and iron content, strengthens bones",
                    "preparation": "Boil drumstick leaves in water or add to dals.",
                    "expert_advice": "Moringa has 4x the calcium of milk."
                }
            ],
            "megatin": [
                {
                    "name": "Ashwagandha (Withania somnifera)",
                    "usage": "1/2 tsp powder with warm milk and ghee",
                    "benefits": "Natural adaptogen, boosts energy, reduces stress and fatigue",
                    "preparation": "Mix 3-5g powder in warm milk. Take twice daily.",
                    "expert_advice": "Known as 'Indian Ginseng', mirrors Megatin's vitality benefits."
                },
                {
                    "name": "Amalaki Rasayana",
                    "usage": "1-2 tablets or 1 tsp churna daily",
                    "benefits": "Richest natural source of Vitamin C and antioxidants",
                    "preparation": "Take with warm water on an empty stomach.",
                    "expert_advice": "Excellent for daily nutritional maintenance."
                },
                {
                    "name": "Shilajit (Mineral pitch)",
                    "usage": "Pea-sized amount with warm milk",
                    "benefits": "Contains 84+ minerals in ionic form for cellular health",
                    "preparation": "Dissolve in warm milk or water.",
                    "expert_advice": "Natural alternative to the mineral components in Megatin."
                }
            ],
            "strepsils": [
                {
                    "name": "Mulethi (Licorice)",
                    "usage": "Chew on a small piece of licorice root",
                    "benefits": "Soothes sore throat, reduces cough",
                    "preparation": "Use organic Mulethi root"
                },
                {
                    "name": "Honey and Ginger",
                    "usage": "Slowly consume 1 tsp mixture",
                    "benefits": "Antibacterial, soothing for throat",
                    "preparation": "Mix fresh ginger juice with raw honey"
                }
            ]
        }
    
    def get_condition_remedies(
        self,
        condition_name: str,
        diagnosis_type: str
    ) -> List[Dict]:
        """Get Ayurvedic remedies for a specific condition"""
        remedies = []
        
        condition_lower = condition_name.lower()
        type_remedies = self.remedy_database.get(diagnosis_type, {})
        
        # Normalize: replace underscores with spaces for comparison
        target = condition_lower.replace('_', ' ')
        
        # Try exact/partial match
        for condition_key, condition_remedies in type_remedies.items():
            key_norm = condition_key.lower().replace('_', ' ')
            if key_norm in target or target in key_norm:
                # Avoid duplicates
                for remedy in condition_remedies:
                    if remedy not in remedies:
                        remedies.append(remedy)
        
        # If no match, return general remedies for the type
        if not remedies and diagnosis_type in self.remedy_database:
            remedies = type_remedies.get("general", [])
            if not remedies:
                # Return first condition's remedies as second-tier fallback
                first_condition = list(type_remedies.values())[0] if type_remedies else []
                remedies = first_condition[:2]
        
        return remedies
    
    def get_medicine_remedies(
        self,
        medicine_name: str,
        category: str = "general"
    ) -> List[Dict]:
        """Get Ayurvedic alternatives for a medicine"""
        medicine_lower = medicine_name.lower()
        
        # Try exact match
        if medicine_lower in self.medicine_remedies:
            return self.medicine_remedies[medicine_lower]
        
        # Try partial match
        for med_key, remedies in self.medicine_remedies.items():
            if med_key in medicine_lower or medicine_lower in med_key:
                return remedies
        
        # Return general immune boosters if no match
        return [
            {
                "name": "Tulsi (Holy Basil)",
                "usage": "Daily consumption for overall health",
                "benefits": "Immune booster, adaptogen",
                "preparation": "Tea or fresh leaves"
            },
            {
                "name": "Ashwagandha",
                "usage": "Take 500mg-1g powder with warm milk",
                "benefits": "Stress relief, immune support",
                "preparation": "500mg-1g powder in warm milk at night"
            }
        ]
    
    def get_recommendations(
        self,
        conditions: List[Dict],
        diagnosis_type: str
    ) -> List[str]:
        """Get general recommendations based on conditions"""
        recommendations = []
        
        if not conditions:
            return ["No specific recommendations. Maintain healthy lifestyle."]
        
        # General recommendations based on type
        if diagnosis_type == "skin":
            recommendations.extend([
                "Maintain proper hydration - drink 8-10 glasses of water daily",
                "Follow a Pitta-pacifying diet (cooling foods, avoid spicy)",
                "Practice daily Abhyanga (oil massage) with suitable oils",
                "Avoid excessive sun exposure, use natural sun protection"
            ])
        elif diagnosis_type == "eye":
            recommendations.extend([
                "Practice Trataka (gazing meditation) for eye health",
                "Reduce screen time, take regular breaks",
                "Apply cool compress with rose water",
                "Ensure adequate sleep (7-8 hours)"
            ])
        elif diagnosis_type == "tongue":
            recommendations.extend([
                "Practice daily tongue scraping (Jihwa Prakshalana)",
                "Improve digestion with proper meal timing",
                "Avoid incompatible food combinations",
                "Consider Panchakarma for deep detoxification"
            ])
        elif diagnosis_type == "nail":
            recommendations.extend([
                "Maintain proper nail hygiene",
                "Include calcium and protein in diet",
                "Massage nails with warm oil regularly",
                "Avoid harsh chemicals and excessive water exposure"
            ])
        
        # Add severity-based recommendations
        severe_conditions = [c for c in conditions if c.get('severity') == 'severe']
        if severe_conditions:
            recommendations.insert(0, "⚠️ IMPORTANT: Consult a qualified Ayurvedic Vaidya or medical doctor immediately for severe conditions.")
        
        return recommendations
