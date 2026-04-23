from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

# --- THEMES ---
themes = {

    "casual": {
        "tops": [{"name": "T-shirt", "color": "White"}, {"name": "Polo", "color": "Blue"}],
        "bottoms": [{"name": "Jeans", "color": "Blue"}, {"name": "Shorts", "color": "Khaki"}],
        "shoes": [{"name": "Sneakers", "color": "White"}],
        "accessories": [{"name": "Watch", "color": "Black"}, {"name": "Sunglasses", "color": "Black"}]
    },

    "streetwear": {
        "tops": [{"name": "Oversized Tee", "color": "Black"}, {"name": "Hoodie", "color": "Grey"}],
        "bottoms": [{"name": "Cargo Pants", "color": "Beige"}, {"name": "Baggy Jeans", "color": "Blue"}],
        "shoes": [{"name": "Sneakers", "color": "White"}],
        "accessories": [{"name": "Chain", "color": "Silver"}, {"name": "Cap", "color": "Black"}]
    },

    "formal": {
        "tops": [{"name": "Shirt", "color": "White"}, {"name": "Blazer", "color": "Black"}],
        "bottoms": [{"name": "Trousers", "color": "Black"}],
        "shoes": [{"name": "Formal Shoes", "color": "Black"}],
        "accessories": [{"name": "Watch", "color": "Silver"}]
    },

    "sporty": {
        "tops": [{"name": "Dry-fit Tee", "color": "Red"}, {"name": "Tank Top", "color": "Black"}],
        "bottoms": [{"name": "Track Pants", "color": "Black"}, {"name": "Shorts", "color": "Grey"}],
        "shoes": [{"name": "Running Shoes", "color": "White"}],
        "accessories": [{"name": "Cap", "color": "Black"}]
    },

    "party": {
        "tops": [{"name": "Shiny Shirt", "color": "Black"}, {"name": "Slim Shirt", "color": "Red"}],
        "bottoms": [{"name": "Slim Pants", "color": "Black"}],
        "shoes": [{"name": "Leather Shoes", "color": "Black"}],
        "accessories": [{"name": "Chain", "color": "Gold"}, {"name": "Watch", "color": "Gold"}]
    },

    "beach": {
        "tops": [{"name": "Linen Shirt", "color": "White"}],
        "bottoms": [{"name": "Shorts", "color": "Blue"}],
        "shoes": [{"name": "Flip Flops", "color": "Brown"}],
        "accessories": [{"name": "Sunglasses", "color": "Black"}, {"name": "Hat", "color": "Beige"}]
    },

    "winter": {
        "tops": [{"name": "Sweater", "color": "Grey"}, {"name": "Jacket", "color": "Black"}],
        "bottoms": [{"name": "Jeans", "color": "Blue"}],
        "shoes": [{"name": "Boots", "color": "Black"}],
        "accessories": [{"name": "Scarf", "color": "Red"}]
    },

    "minimalist": {
        "tops": [{"name": "Plain Tee", "color": "White"}],
        "bottoms": [{"name": "Slim Pants", "color": "Black"}],
        "shoes": [{"name": "Sneakers", "color": "White"}],
        "accessories": [{"name": "Watch", "color": "Black"}]
    },

    "vintage": {
        "tops": [{"name": "Retro Shirt", "color": "Brown"}],
        "bottoms": [{"name": "High-waist Pants", "color": "Beige"}],
        "shoes": [{"name": "Loafers", "color": "Brown"}],
        "accessories": [{"name": "Glasses", "color": "Black"}]
    },

    "smart_casual": {
        "tops": [{"name": "Shirt", "color": "Blue"}],
        "bottoms": [{"name": "Chinos", "color": "Beige"}],
        "shoes": [{"name": "Loafers", "color": "Brown"}],
        "accessories": [{"name": "Watch", "color": "Silver"}]
    },

    "date": {
        "tops": [{"name": "Fitted Shirt", "color": "Black"}],
        "bottoms": [{"name": "Slim Jeans", "color": "Blue"}],
        "shoes": [{"name": "Sneakers", "color": "White"}],
        "accessories": [{"name": "Perfume", "color": "N/A"}]
    },

    "college": {
        "tops": [{"name": "Hoodie", "color": "Grey"}],
        "bottoms": [{"name": "Jeans", "color": "Blue"}],
        "shoes": [{"name": "Sneakers", "color": "White"}],
        "accessories": [{"name": "Backpack", "color": "Black"}]
    },

    "ethnic": {
        "tops": [{"name": "Kurta", "color": "White"}],
        "bottoms": [{"name": "Pajama", "color": "Beige"}],
        "shoes": [{"name": "Mojaris", "color": "Brown"}],
        "accessories": [{"name": "Bracelet", "color": "Gold"}]
    },

    "luxury": {
        "tops": [{"name": "Designer Shirt", "color": "Black"}],
        "bottoms": [{"name": "Tailored Pants", "color": "Black"}],
        "shoes": [{"name": "Leather Shoes", "color": "Black"}],
        "accessories": [{"name": "Luxury Watch", "color": "Gold"}]
    },

    "airport": {
        "tops": [{"name": "Hoodie", "color": "Black"}],
        "bottoms": [{"name": "Joggers", "color": "Grey"}],
        "shoes": [{"name": "Sneakers", "color": "White"}],
        "accessories": [{"name": "Backpack", "color": "Black"}]
    }
}

# --- SCORE ---
def calculate_score(top, bottom, shoes, acc):
    score = 6
    if top["color"] != bottom["color"]:
        score += 1
    if shoes["color"] in ["White", "Black"]:
        score += 1
    if len(acc) >= 1:
        score += 1
    return min(score, 10)

# --- SUGGESTION ---
def generate_suggestion(score, theme):
    if score >= 8:
        return f"🔥 Strong {theme} look. Clean and balanced."
    elif score >= 6:
        return f"👍 Good {theme} outfit. Try layering."
    else:
        return f"⚠️ Improve the {theme} outfit with better contrast."

# --- GENERATE ---
def generate_outfit(theme):
    data = themes.get(theme, themes["casual"])

    top = random.choice(data["tops"])
    bottom = random.choice(data["bottoms"])
    shoes = random.choice(data["shoes"])
    acc = random.sample(data["accessories"], min(len(data["accessories"]), 2))

    score = calculate_score(top, bottom, shoes, acc)
    suggestion = generate_suggestion(score, theme)

    return {
        "top": top,
        "bottom": bottom,
        "shoes": shoes,
        "accessories": acc,
        "score": score,
        "suggestion": suggestion,
        "theme": theme
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_outfit", methods=["POST"])
def get_outfit():
    theme = request.json.get("theme")
    return jsonify(generate_outfit(theme))

if __name__ == "__main__":
    app.run(debug=True)