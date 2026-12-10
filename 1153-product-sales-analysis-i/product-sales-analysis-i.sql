# Write your MySQL query statement below
SELECT
    product.product_name,
    sales.year,
    sales.price
FROM Sales
INNER JOIN Product
    ON Sales.product_id = Product.product_id;