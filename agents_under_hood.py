from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage
from langchain.tools import tool
from langsmith import traceable
load_dotenv()

MAX_ITERATIONS = 10
model = "qwen3:1.7b"


def main():
    pass


@tool
def get_product_price(product: str) -> float:
    """Look up the price of a product in the catalog"""
    print(f"Executing get_product_price(product='{product}')")
    prices = {"laptop": 1299.99, "headphones": 145.95, "keyboard": 89.50}
    return prices.get(product, 0)


@tool
def apply_discount(price: float, discount_tier: str) -> float:
    """Apply a discount tier to a price and return the final price.
    Available tiers: Bronze, Silver, Gold"""
    print(
        f"Executing apply_discount(price='{price}', discount_tier='{discount_tier}')")
    discount_percentages = {"bronze": 5, "silver": 12, "gold": 23}
    discount = discount_percentages.get(discount_tier, 0)
    return round(price * (1 - discount / 100), 2)

@traceable(name="agents-under-hood")
def run_agent(question: str) -> None:
    pass

if __name__ == "__main__":
    print("Hello langchain agent (.bind_tools)!")
    print()
    run_agent("What is the price of a laptop after applying a gold discount?")

    main()
