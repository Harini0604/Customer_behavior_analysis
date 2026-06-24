
select * from customer limit 20

select gender,SUM(purchase_amount) as revenue
from customer
group by gender

select max(purchase_amount) as highest_purchase 
from customer

select min(purchase_amount)as lowest_purchase
from customer

select age_group,avg(purchase_amount)as revenue
from customer
group by age_group

select category ,sum(purchase_amount)as revenue
from customer
group by category
order by revenue desc
