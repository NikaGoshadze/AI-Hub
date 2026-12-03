from dataclasses import dataclass


@dataclass(frozen=True)
class BookSearchResult:
    title: str
    authors: str


@dataclass(frozen=True)
class PricedBookItem:
    name: str
    quantity: int
    unit_price: float
    total_price: float


def lookup_books(query: str, vectorstore, limit: int = 3) -> tuple[list[BookSearchResult], int]:
    results = vectorstore.similarity_search(query, k=limit)
    structured_results = [
        BookSearchResult(
            title=doc.metadata.get('title', 'N/A'),
            authors=doc.metadata.get('authors', 'N/A')
        )
        for doc in results
    ]
    return structured_results, len(structured_results)


def search_books(query: str, vectorstore, limit: int = 3) -> str:
    results, _ = lookup_books(query, vectorstore, limit=limit)
    if not results:
        return "No relevant books found in the database."
    
    response_string = "Found the following relevant books in the database:\n"
    for doc in results:
        response_string += f"- Title: {doc.title}, Authors: {doc.authors}\n"
    return response_string


def price_book_item(name: str, quantity: int, unit_price: float) -> PricedBookItem:
    if not name:
        raise ValueError("name must not be empty")
    if quantity <= 0:
        raise ValueError("quantity must be greater than zero")
    if unit_price < 0:
        raise ValueError("unit_price must not be negative")

    return PricedBookItem(
        name=name,
        quantity=quantity,
        unit_price=unit_price,
        total_price=quantity * unit_price,
    )
