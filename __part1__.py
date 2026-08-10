raw_books = [ 
{"title": "  Clean Code  ", "price": 450000, "status": "available"}, 
{"title": "the pragmatic programmer", "price": 550000, "status": "available"}, 
{"title": "Design Patterns", "price": 850000, "status": "borrowed"}, 
{"title": "Intro Python 101", "price": 120000, "status": "maintenance"}, 
{"title": "Understanding FastAPI", "price": 380000, "status": "available"} 
]

def clean_and_validate_dishes(books):
    cleaned_dishes = []
    for item in books:
        dish = item.copy()
        name = dish["title"].strip()
        name = " ".join([word.capitalize() for word in name.split()])
        
        if len(name) >= 2 :
            dish["title"] = name
            cleaned_dishes.append(dish)
            
    return cleaned_dishes

def search_books(books, max_price, status=None):
    result = []
    for book in books:
        if book["price"] <= max_price:
            if status is None or book["status"] == status:
                result.append(book)
    return result

def sort_books_by_price_desc(books):
    books_copy = [book.copy() for book in books]
    n = len(books_copy)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if books_copy[j]["price"] < books_copy[j + 1]["price"]:
                books_copy[j], books_copy[j + 1] = books_copy[j + 1], books_copy[j]
                swapped = True
        if not swapped:
            break
    return books_copy

# Test Phần 1
if __name__ == "__part1__":
    cleaned = clean_and_validate_dishes(raw_books)
    print("1. Cleaned Dishes:", cleaned)
    print("2. Search Results:", search_books(cleaned, 550000, "available"))
    print("3. Sorted Dishes (Price Desc):", sort_books_by_price_desc(cleaned))
    
    
    