-- Write your PostgreSQL query statement below

select 
TO_CHAR(trans_date, 'YYYY-MM') as  month,
country,
count(*) as trans_count,
COALESCE(
    COUNT(*) FILTER (WHERE state = 'approved'),
    0
) AS approved_count,
sum(amount) as trans_total_amount,
COALESCE(
    SUM(amount) FILTER (WHERE state = 'approved'),
    0
) AS approved_total_amount
from transactions
group by month, country
