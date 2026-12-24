
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Fashion Icon Dresses API")

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- SAMPLE OUTFITS ----------------

outfits = [
    {
        "id": 1,
        "name": "Elegant Party Look",
        "category": "Western",
        "occasion": "Party",
        "style": "Elegant",
        "color": "Black",
        "price": 4999,
        "image": "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=600"
    },
    {
        "id": 2,
        "name": "Traditional Saree Look",
        "category": "Ethnic",
        "occasion": "Wedding",
        "style": "Traditional",
        "color": "Red",
        "price": 3999,
        "image": "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=600"
    },
    {
        "id": 3,
        "name": "Casual Summer Dress",
        "category": "Western",
        "occasion": "Casual",
        "style": "Casual",
        "color": "White",
        "price": 1999,
        "image": "https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=600"
    },
    {
        "id": 4,
        "name": "Modern Party Gown",
        "category": "Western",
        "occasion": "Party",
        "style": "Modern",
        "color": "Blue",
        "price": 5999,
        "image": "https://images.unsplash.com/photo-1509631179647-0177331693ae?w=600"
    }
]

# ---------------- WARDROBE DATA ----------------

wardrobe = [
    {
        "id": 1,
        "name": "Black Dress",
        "category": "Western",
        "color": "Black",
        "image": "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=600"
    },
    {
        "id": 2,
        "name": "Red Saree",
        "category": "Ethnic",
        "color": "Red",
        "image": "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=600"
    }
]

# ---------------- FASHION ICON DATA ----------------

fashion_icons_data = [
    {
        "id": 1,
        "icon": "Audrey Hepburn",
        "dress": "Little Black Dress",
        "year": 1961,
        "movie": "Breakfast at Tiffany's",
        "color": "Black",
        "price": 4999,
        "style": "Elegant",
        "image": "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=600"
    },
    {
        "id": 2,
        "icon": "Marilyn Monroe",
        "dress": "White Halter Dress",
        "year": 1955,
        "movie": "The Seven Year Itch",
        "color": "White",
        "price": 3999,
        "style": "Classic",
        "image": "https://images.unsplash.com/photo-1591369822096-ffd140ec948f?w=600"
    },
    {
        "id": 3,
        "icon": "Princess Diana",
        "dress": "Revenge Dress",
        "year": 1994,
        "movie": "Serpentine Gallery",
        "color": "Black",
        "price": 7999,
        "style": "Bold",
        "image": "https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=600"
    },
    {
        "id": 4,
        "icon": "Deepika Padukone",
        "dress": "Red Saree Look",
        "year": 2023,
        "movie": "Cannes Red Carpet",
        "color": "Red",
        "price": 12999,
        "style": "Traditional",
        "image": "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=600"
    },
    {
        "id": 5,
        "icon": "Priyanka Chopra",
        "dress": "Trench Coat Gown",
        "year": 2017,
        "movie": "Met Gala",
        "color": "Beige",
        "price": 15999,
        "style": "Modern",
        "image": "https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=600"
    },
    {
        "id": 6,
        "icon": "Aishwarya Rai",
        "dress": "Butterfly Gown",
        "year": 2018,
        "movie": "Cannes",
        "color": "Blue",
        "price": 18999,
        "style": "Glamorous",
        "image": "https://images.unsplash.com/photo-1509631179647-0177331693ae?w=600"
    }
]

# ---------------- WISHLIST DATA ----------------

wishlist = []

# ---------------- REQUEST MODELS ----------------

class WardrobeItem(BaseModel):
    name: str
    category: str
    color: str
    image: str = ""


class WishlistItem(BaseModel):
    name: str
    price: int
    image: str = ""


# ---------------- HOME API ----------------

@app.get("/")
def home():
    return {
        "message": "Welcome to Fashion Icon Dresses API",
        "status": "Backend Running Successfully"
    }


# ---------------- OUTFIT API ----------------

@app.get("/outfits")
def get_outfits():
    return outfits


@app.get("/outfits/recommend")
def recommend_outfit(
    occasion: str = "All",
    style: str = "All"
):
    result = outfits

    if occasion != "All":
        result = [
            item for item in result
            if item["occasion"] == occasion
        ]

    if style != "All":
        result = [
            item for item in result
            if item["style"] == style
        ]

    return result


# ---------------- WARDROBE API ----------------

@app.get("/wardrobe")
def get_wardrobe():
    return wardrobe


@app.post("/wardrobe")
def add_wardrobe(item: WardrobeItem):

    new_item = item.model_dump()

    new_item["id"] = max(
        [x["id"] for x in wardrobe],
        default=0
    ) + 1

    wardrobe.append(new_item)

    return {
        "message": "Item added successfully",
        "item": new_item
    }


@app.delete("/wardrobe/{item_id}")
def delete_wardrobe(item_id: int):

    for item in wardrobe:
        if item["id"] == item_id:
            wardrobe.remove(item)
            return {"message": "Item deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Item not found"
    )


# ---------------- DASHBOARD API ----------------

@app.get("/dashboard")
def dashboard():

    return {
        "total_outfits": len(outfits),
        "total_wardrobe": len(wardrobe),
        "total_wishlist": len(wishlist),
        "total_fashion_icons": len(fashion_icons_data),

        "wardrobe_categories": {
            "Western": sum(
                1 for x in wardrobe
                if x["category"] == "Western"
            ),

            "Ethnic": sum(
                1 for x in wardrobe
                if x["category"] == "Ethnic"
            )
        }
    }


# ---------------- FASHION ICONS API ----------------

@app.get("/fashion-icons")
def fashion_icons():
    return fashion_icons_data


@app.get("/fashion-icons/search")
def search_icon(style: str = "All"):

    if style == "All":
        return fashion_icons_data

    return [
        item for item in fashion_icons_data
        if item["style"] == style
    ]


# ---------------- WISHLIST API ----------------

@app.get("/wishlist")
def get_wishlist():
    return wishlist


@app.post("/wishlist")
def add_wishlist(item: WishlistItem):

    for existing in wishlist:
        if existing["name"] == item.name:
            return {"message": "Already in wishlist"}

    new_item = item.model_dump()
    wishlist.append(new_item)

    return {
        "message": "Added to wishlist successfully"
    }


@app.delete("/wishlist/{item_name}")
def remove_wishlist(item_name: str):

    for item in wishlist:
        if item["name"] == item_name:
            wishlist.remove(item)
            return {"message": "Removed from wishlist"}

    raise HTTPException(
        status_code=404,
        detail="Wishlist item not found"
    )
