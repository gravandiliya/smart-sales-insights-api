from fastapi import APIRouter
from analyzer import Analyzer

router = APIRouter()


@router.get("/sales-by-category")
def sales_by_category():

    analyzer = Analyzer()
    data = analyzer.sales_by_category()
    analyzer.close()

    return data.to_dict(orient="records")


@router.get("/top-products")
def top_products():

    analyzer = Analyzer()
    data = analyzer.top_products()
    analyzer.close()

    return data.to_dict(orient="records")


@router.get("/top-customers")
def top_customers():

    analyzer = Analyzer()
    data = analyzer.top_customers()
    analyzer.close()

    return data.to_dict(orient="records")


@router.get("/monthly-sales")
def monthly_sales():

    analyzer = Analyzer()
    data = analyzer.monthly_sales()
    analyzer.close()

    return data.to_dict(orient="records")


@router.get("/signup-behavior")
def signup_behavior():

    analyzer = Analyzer()
    data = analyzer.signup_behavior()
    analyzer.close()

    return data.to_dict(orient="records")