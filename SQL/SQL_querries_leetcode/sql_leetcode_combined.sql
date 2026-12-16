-- Write a SQL query to report the first name, last name,
city and state of each person in the Person table. If there is no address
for a person, report null instead.
--175 https://leetcode.com/problems/combine-two-tables/
-- Table: Person
-- +------------+---------+
-- | Column Name | Type    |
-- +------------+---------+
-- | personId   | int     |
-- | firstName  | varchar |
-- | lastName   | varchar |
-- +------------+---------+
-- personId is the primary key for this table.
-- Table: Address
-- +------------+---------+
-- | Column Name | Type    |
-- +------------+---------+
-- | addressId  | int     |
-- | personId   | int     |
-- | city       | varchar |
-- | state      | varchar |
-- +------------+---------+
-- addressId is the primary key for this table.
# passed 2-Apr-2026
SELECT pr.firstName as firstName, pr.lastName as lastName, ad.city as city, ad.state as state
from Person as pr left join Address as ad on pr.personId = ad.personId

-- 176 https://leetcode.com/problems/second-highest-salary/
-- Write a SQL query to get the second highest salary from the Employee table.
-- Table: Employee
-- +-------------+---------+
-- | Column Name  | Type    |
-- +-------------+---------+
-- | id          | int     |
-- | salary      | int     |
-- +-------------+---------+
-- id is the primary key for this table.
-- Note: If there is no second highest salary, the query should return null.

# passed 2-Apr-2026
SELECT IFNULL((SELECT DISTINCT E.SALARY AS SecondHighestSalary FROM EMPLOYEE AS E ORDER BY E.SALARY DESC LIMIT 1 OFFSET 1), NULL) AS SecondHighestSalary
-- Service If SQl statement  - SELECT COUNT(*) FROM EMPLOYEE - to check if there is more than 1 employee in the table, if there is more than 1 employee then return 7 else return null
-- SELECT IF((SELECT COUNT(*) FROM EMPLOYEE) > 1, 7, NULL) AS E


-- 177 related to 176
-- https://leetcode.com/problems/nth-highest-salary/
CREATE FUNCTION getNthHighestSalary(N INT) RETURNS INT
BEGIN
  DECLARE calc_ofset INT;
  SET calc_ofset = N - 1;
  RETURN (
      # Write your MySQL query statement below.
      SELECT IFNULL((SELECT DISTINCT E.SALARY AS SecondHighestSalary FROM EMPLOYEE AS E ORDER BY E.SALARY DESC LIMIT 1 OFFSET calc_ofset), NULL) AS SecondHighestSalary
  );
END


--178 https://leetcode.com/problems/rank-scores/
# Write a SQL query to rank the scores of the students,
# where the highest score gets the rank 1.
# If there are ties, assign them the same rank and skip the next ranks.
# Table: Scores
# +-------------+---------+
# | Column Name  | Type    |
# +-------------+---------+
# | id          | int     |
# | score       | int     |
# +-------------+---------+
# id is the primary key for this table.

# row numbers
-- SELECT ROW_NUMBER() OVER() FROM SCORES
# row numbers with exact name
-- SELECT ROW_NUMBER() OVER() AS 'rank' FROM (SELECT ROW_NUMBER() OVER() FROM SCORES) AS SCR
# only distinct values ordered by value desc
-- Select Distinct Score as score_distinct FROM SCORES ORDER BY score_distinct DESC
# only distinct values ordered by value desc with rank
-- SELECT score_distinct as score, ROW_NUMBER() OVER() AS 'rank' FROM (Select Distinct Score as score_distinct FROM SCORES ORDER BY score_distinct DESC) as scr

SELECT SC.score, VALID_RANK.rank FROM Scores as SC
LEFT JOIN   (
    SELECT score_distinct as score, ROW_NUMBER() OVER() AS 'rank'
        FROM (Select Distinct Score as score_distinct FROM SCORES ORDER BY score_distinct DESC) as scr
            ) AS VALID_RANK ON SC.score = VALID_RANK.score ORDER BY SC.score DESC

--181 https://leetcode.com/problems/employees-earning-more-than-their-managers/description/
# PASSED 3-Apr-2026
# Write your MySQL query statement below
-- SELECT E.* FROM EMPLOYEE AS E WHERE E.MANAGERID IS NOT NULL
-- SELECT E.* FROM EMPLOYEE AS E WHERE E.MANAGERID IS NULL
-- SELECT EM.NAME AS EMPLOYEE FROM
--     (SELECT E.* FROM EMPLOYEE AS E WHERE E.MANAGERID IS NOT NULL) AS EM
-- LEFT JOIN
--     (SELECT E.* FROM EMPLOYEE AS E WHERE E.MANAGERID IS NULL) AS MN ON MN.ID = EM.MANAGERID
--     WHERE EM.SALARY > MN.SALARY

-- SELECT MANAGERID
-- SELECT DISTINCT E.MANAGERID AS ID FROM EMPLOYEE AS E WHERE E.MANAGERID IS NOT NULL

SELECT EM.NAME AS EMPLOYEE FROM
    (SELECT E.* FROM EMPLOYEE AS E WHERE E.MANAGERID IS NOT NULL) AS EM
LEFT JOIN
    (SELECT E.* FROM EMPLOYEE AS E WHERE E.ID
        IN (SELECT DISTINCT E.MANAGERID AS ID FROM EMPLOYEE AS E WHERE E.MANAGERID IS NOT NULL)
    )
AS MN ON MN.ID = EM.MANAGERID
WHERE EM.SALARY > MN.SALARY

# PASSED 4-Apr-2026

-- 182 https://leetcode.com/problems/duplicate-emails/
# Write a SQL query to find all duplicate emails in a table named Person.
# Table: Person
# +-------------+---------+
# | Column Name  | Type    |
# +-------------+---------+
# | id          | int     |
# | email       | varchar |
# +-------------+---------+
# id is the primary key for this table.

SELECT COUNTED.EMAIL AS EMAIL
FROM
(SELECT P.EMAIL, COUNT(P.EMAIL) AS TOTAL FROM PERSON AS P GROUP BY P.EMAIL) AS COUNTED
WHERE COUNTED.TOTAL > 1

# PASSED 5-Apr-2026

-- 183 https://leetcode.com/problems/customers-who-never-order/
# Write a SQL query to find all customers who never order anything.
# Table: Customers
# +-------------+---------+
# | Column Name  | Type    |
# +-------------+---------+
# | id          | int     |
# | name        | varchar |
# +-------------+---------+
# id is the primary key for this table.
# Table: Orders
# +-------------+---------+
# | Column Name  | Type    |
# +-------------+---------+
# | id          | int     |
# | customerId  | int     |
# +-------------+---------+
# id is the primary key for this table.
SELECT CU.NAME AS CUSTOMERS
FROM CUSTOMERS AS CU LEFT
JOIN ORDERS AS OD ON CU.ID = OD.CUSTOMERID
WHERE OD.CUSTOMERID IS NULL

--184 https://leetcode.com/problems/department-highest-salary/
# Write a SQL query to find the highest salary of each department.
# Table: Employee
# +-------------+---------+
# | Column Name  | Type    |
# +-------------+---------+
# | id          | int     |
# | name        | varchar |
# | salary      | int     |
# | departmentId | int     |
# +-------------+---------+
# id is the primary key for this table.
# Table: Department
# +-------------+---------+
# | Column Name  | Type    |
# +-------------+---------+
# | id          | int     |
# | name        | varchar |
# +-------------+---------+
# id is the primary key for this table.
SELECT D.NAME AS Department, FD.Employee, FD.SALARY FROM
    (
    SELECT E.DEPARTMENTID, E.NAME AS Employee, E.SALARY as Salary FROM EMPLOYEE AS E LEFT JOIN
        (
        SELECT MAX(EM.SALARY) AS 'SALARY', EM.DEPARTMENTID FROM EMPLOYEE AS EM GROUP BY EM.DEPARTMENTID
        ) AS HS ON HS.DEPARTMENTID = E.DEPARTMENTID
        WHERE E.SALARY = HS.SALARY
    ) AS FD LEFT JOIN DEPARTMENT AS D ON D.ID = FD.DEPARTMENTID

--196 https://leetcode.com/problems/delete-duplicate-emails/ PASSED 8-Apr-2026
# Write a SQL query to delete all duplicate email entries in a table named Person, keeping only the entry with the smallest id.
# Table: Person
# +-------------+---------+
# | Column Name  | Type    |
# +-------------+---------+
# | id          | int     |
# | email       | varchar |
# +-------------+---------+
# id is the primary key for this table.

DELETE P1 FROM PERSON AS P1
JOIN PERSON AS P2
ON P1.ID > P2.ID AND P1.EMAIL = P2.EMAIL

--197 https://leetcode.com/problems/rising-temperature/description/ passed 19-Apr-2026
# Write a SQL query to find all dates' Ids with higher temperatures compared to the previous day.
# Table: Weather
# +-------------+---------+
# | Column Name  | Type    |
# +-------------+---------+
# | Id          | int     |
# | RecordDate  | date    |
# | Temperature  | int     |
# +-------------+---------+
# Id is the primary key for this table.
# Write your MySQL query statement below
-- SELECT W1.ID AS Id, W1.RECORDDATE, W2.RECORDDATE AS R2, W1.TEMPERATURE, W2.TEMPERATURE AS T2 FROM WEATHER W1
--     LEFT JOIN WEATHER W2 ON W1.RECORDDATE = W2.RECORDDATE+1
--     WHERE W1.TEMPERATURE > W2.TEMPERATURE

SELECT W1.ID AS Id FROM WEATHER W1
    LEFT JOIN WEATHER W2 ON W1.RECORDDATE = W2.RECORDDATE + 1
    WHERE W1.TEMPERATURE > W2.TEMPERATURE

failed for
| id | recordDate | temperature |
| -- | ---------- | ----------- |
| 1  | 2015-01-31 | 10          |
| 2  | 2015-02-01 | 25          |
| 3  | 2015-02-03 | 20          |
| 4  | 2015-02-04 | 30          |
expected output
| id |
| -- |
| 2  |
| 4  |

Output
| Id |
| -- |
| 4  |

Worked version:

SELECT W1.ID AS Id FROM WEATHER W1
    JOIN WEATHER W2
    ON W1.RECORDDATE = DATE_ADD(W2.RecordDate, INTERVAL 1 DAY) -- better performance
    -- ON DATEDIFF(W1.RecordDate, W2.RecordDate) = 1
    WHERE W1.TEMPERATURE > W2.TEMPERATURE

-- 511 https://leetcode.com/problems/game-play-analysis-i/description/ passed 25-Apr-2026
-- Write a solution to find the first login date for each player.
-- Table: Activity
-- +-------------+---------+
-- | Column Name  | Type    |
-- +-------------+---------+
-- | player_id    | int     |
-- | device_id    | int     |
-- | event_date   | date    |
-- | game_played  | varchar |
-- +-------------+---------+

SELECT A.PLAYER_ID, MIN(A.EVENT_DATE) AS FIRST_LOGIN
FROM ACTIVITY A
GROUP BY A.PLAYER_ID

--570. Managers with at Least 5 Direct Reports Passed 4-Jul-2026
--Table: Employee
--
--+-------------+---------+
--| Column Name | Type    |
--+-------------+---------+
--| id          | int     |
--| name        | varchar |
--| department  | varchar |
--| managerId   | int     |
--+-------------+---------+
--id is the primary key (column with unique values) for this table.
--Each row of this table indicates the name of an employee, their department, and the id of their manager.
--If managerId is null, then the employee does not have a manager.
--No employee will be the manager of themself.
--
--
--Write a solution to find managers with at least five direct reports.
--
--Return the result table in any order.
--
--The result format is in the following example.
--
--
--
--Example 1:
--
--Input:
--Employee table:
--+-----+-------+------------+-----------+
--| id  | name  | department | managerId |
--+-----+-------+------------+-----------+
--| 101 | John  | A          | null      |
--| 102 | Dan   | A          | 101       |
--| 103 | James | A          | 101       |
--| 104 | Amy   | A          | 101       |
--| 105 | Anne  | A          | 101       |
--| 106 | Ron   | B          | 101       |
--+-----+-------+------------+-----------+
--Output:
--+------+
--| name |
--+------+
--| John |
--+------+

# Write your MySQL query statement below
SELECT E1.name FROM EMPLOYEE E1 WHERE E1.ID IN
    (
    SELECT M1.managerID FROM
        (
        SELECT E.managerID, COUNT(E.managerID) AS NUMBER FROM EMPLOYEE E GROUP BY E.managerID
        ) M1
        WHERE M1.NUMBER > 4
    )


-- 584 https://leetcode.com/problems/find-customer-referee/description/ 1-MAY-2026 PASS
--table: Customer
--
--+-------------+---------+
--| Column Name | Type    |
--+-------------+---------+
--| id          | int     |
--| name        | varchar |
--| referee_id  | int     |
--+-------------+---------+
--In SQL, id is the primary key column for this table.
--Each row of this table indicates the id of a customer, their name, and the id of the customer who referred them.
SELECT C.NAME FROM CUSTOMER C WHERE C.REFEREE_ID IS NULL OR C.REFEREE_ID != 2

--577 https://leetcode.com/problems/employee-bonus/description/ passed 9-MAY-2026
-- Table: Employee
-- +-------------+---------+
-- | Column Name  | Type    |
-- +-------------+---------+
-- | id          | int     |
-- | name        | varchar |
-- | salary      | int     |
-- | departmentId | int     |
-- +-------------+---------+
-- id is the primary key for this table.
--Table: Bonus
--
--+-------------+------+
--| Column Name | Type |
--+-------------+------+
--| empId       | int  |
--| bonus       | int  |
--+-------------+------+
--empId is the column of unique values for this table.
--empId is a foreign key (reference column) to empId from the Employee table.
--Each row of this table contains the id of an employee and their respective bonus.
--
--Write a solution to report the name and bonus amount of each employee who satisfies either of the following:
--
--The employee has a bonus less than 1000.
--The employee did not get any bonus.
--Return the result table in any order.

SELECT E.NAME, B.BONUS
    FROM EMPLOYEE E LEFT JOIN BONUS B ON E.EMPID = B.EMPID
        WHERE B.BONUS < 1000 OR B.BONUS IS NULL

-- 585 https://leetcode.com/problems/investments-in-2016/description/ PASSED 17-MAY-2026
# Write your MySQL query statement below
SELECT ROUND(SUM(S.TIV_2016), 2) AS tiv_2016 FROM
    (
    SELECT I2.PID, I2.TIV_2016 FROM INSURANCE I2 WHERE
        I2.TIV_2015 IN
        (
        SELECT I1.TIV_2015 FROM
            (
            SELECT I.PID, I.TIV_2015, COUNT(I.TIV_2015) AS T5
            FROM INSURANCE I  GROUP BY I.TIV_2015
            ) AS I1 WHERE I1.T5 > 1
        )

        AND I2.PID NOT IN
        (
        -- find not unique location (repeated latitude & longitude)
        SELECT I4.PID FROM INSURANCE I4 RIGHT JOIN
            (
            SELECT i.lat, i.lon, COUNT(*) AS cnt
            FROM INSURANCE I
            GROUP BY i.lat, i.lon
            HAVING COUNT(*) > 1
            ) L1 ON I4.LAT = L1.LAT AND I4.LON = L1.LON
        )
    ) AS S

-- 595 https://leetcode.com/problems/big-countries/description/ passed 14-MAY-2026
--A country is big if:
--
--it has an area of at least three million (i.e., 3000000 km2), or
--it has a population of at least twenty-five million (i.e., 25000000).
--Write a solution to find the name, population, and area of the big countries.
--
--Return the result table in any order.

# Table: World
# +-------------+---------+
# | Column Name  | Type    |
# +-------------+---------+
# | name        | varchar |
# | continent   | varchar |
# | area        | int     |
# | population  | int     |
# | gdp         | int     |
# +-------------+---------+
SELECT W.NAME, W.POPULATION, W.AREA FROM WORLD W WHERE W.AREA >= 3000000 OR W.POPULATION >= 25000000


# 602 https://leetcode.com/problems/friend-requests-ii-who-has-the-most-friends/description/ passed 20-MAY-2026
# Write a SQL query to find the name of the person who has the most friends.
# Table: RequestAccepted
+----------------+---------+
| Column Name    | Type    |
+----------------+---------+
| requester_id   | int     |
| accepter_id    | int     |
| accept_date    | date    |
+----------------+---------+
# (requester_id, accepter_id) is the primary key (combination of columns with unique values) for this table.
SELECT RA1.ID AS id, SUM(RA1.NUM) as num FROM
(SELECT RA.requester_id AS ID, COUNT(*) AS NUM FROM RequestAccepted RA GROUP BY RA.requester_id
UNION All
SELECT RA.accepter_id AS ID, COUNT(*) AS NUM FROM RequestAccepted RA GROUP BY RA.accepter_id) RA1
GROUP BY RA1.ID ORDER BY num desc LIMIT 1

6O7 https://leetcode.com/problems/sales-person  passes 26-06-07
table: SalesPerson

+-----------------+---------+
| Column Name     | Type    |
+-----------------+---------+
| sales_id        | int     |
| name            | varchar |
| salary          | int     |
| commission_rate | int     |
| hire_date       | date    |
+-----------------+---------+
sales_id is the primary key (column with unique values) for this table.
Each row of this table indicates the name and the ID of a salesperson alongside their salary, commission rate, and hire date.


Table: Company

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| com_id      | int     |
| name        | varchar |
| city        | varchar |
+-------------+---------+
com_id is the primary key (column with unique values) for this table.
Each row of this table indicates the name and the ID of a company and the city in which the company is located.


Table: Orders

+-------------+------+
| Column Name | Type |
+-------------+------+
| order_id    | int  |
| order_date  | date |
| com_id      | int  |
| sales_id    | int  |
| amount      | int  |
+-------------+------+
order_id is the primary key (column with unique values) for this table.
com_id is a foreign key (reference column) to com_id from the Company table.
sales_id is a foreign key (reference column) to sales_id from the SalesPerson table.
Each row of this table contains information about one order. This includes the ID of the company, the ID of the salesperson, the date of the order, and the amount paid.


Write a solution to find the names of all the salespersons who did not have any orders related to the company with the name "RED".

Return the result table in any order.

The result format is in the following example.

SELECT S.name FROM SalesPerson S
    WHERE S.SALES_ID NOT IN
    (
    SELECT O.SALES_ID FROM ORDERS O
        WHERE O.COM_ID IN
        (
        SELECT C.COM_ID FROM COMPANY C WHERE C.NAME = "RED"
        )
    )

610 https://leetcode.com/problems/triangle-judgement/description/ passed 21-MAY-2026
# Write a SQL query to determine if three given sides can form a triangle.
# Table: Triangle
--+-------------+------+
--| Column Name | Type |
--+-------------+------+
--| x           | int  |
--| y           | int  |
--| z           | int  |
--+-------------+------+
SELECT x, y, z, IF(X + Y > Z AND X + Z > Y AND Y + Z > X, "Yes", "No") as triangle from Triangle


619 https://leetcode.com/problems/biggest-single-number/description/ passed 14-Jun-2026

MyNumbers

+-------------+------+
| Column Name | Type |
+-------------+------+
| num         | int  |
+-------------+------+
This table may contain duplicates (In other words, there is no primary key for this table in SQL).
Each row of this table contains an integer.


A single number is a number that appeared only once in the MyNumbers table.

Find the largest single number. If there is no single number, report null.

The result format is in the following example.
SELECT MAX(RS.NUM) AS num FROM
(
SELECT MN.NUM, COUNT(MN.NUM) AS TOTAL FROM MYNUMBERS MN GROUP BY MN.NUM
) RS WHERE RS.TOTAL = 1


# 626. Exchange Seats

SQL Schema
Pandas Schema
Table: Seat

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| id          | int     |
| student     | varchar |
+-------------+---------+
id is the primary key (unique value) column for this table.
Each row of this table indicates the name and the ID of a student.
The ID sequence always starts from 1 and increments continuously.


Write a solution to swap the seat id of every two consecutive students. If the number of students is odd, the id of the last student is not swapped.

Return the result table ordered by id in ascending order.

SELECT * FROM (
SELECT S1.ID, IFNULL(S2.STUDENT, S1.STUDENT)  AS STUDENT FROM SEAT S1 LEFT JOIN SEAT S2 ON S2.ID = S1.ID + 1 WHERE S1.ID %2 != 0
UNION
SELECT S1.ID, S2.STUDENT AS STUDENT  FROM SEAT S1 LEFT JOIN SEAT S2 ON S2.ID = S1.ID - 1 WHERE S1.ID %2 = 0
) AS S3 ORDER BY ID

# 627 https://leetcode.com/problems/swap-sex-of-employees/description/ passed 22-MAY-2026


# Write a SQL UPDATE query to swap the sex
SALARY
+-------------+----------+
| Column Name | Type     |
+-------------+----------+
| id          | int      |
| name        | varchar  |
| sex         | ENUM     |
| salary      | int      |
+-------------+----------+


UPDATE SALARY SET sex = IF(sex = "m", "f", "m")

626https://leetcode.com/problems/exchange-seats/description/ in progress 25/5/2026

Table: Seat

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| id          | int     |
| student     | varchar |
+-------------+---------+
id is the primary key (unique value) column for this table.
Each row of this table indicates the name and the ID of a student.
The ID sequence always starts from 1 and increments continuously.


Write a solution to swap the seat id of every two consecutive students. If the number of students is odd, the id of the last student is not swapped.

Return the result table ordered by id in ascending order.
-- interim solution
SELECT S5.ID AS id, S5.SEAT as student FROM
(
SELECT S_FUL.ID, IF(S_FUL.ID%2 != 0, S1.STUDENT, S2.STUDENT ) AS SEAT FROM
Seat S_FUL INNER JOIN (SELECT S1.ID, S1.STUDENT FROM SEAT S1 WHERE S1.ID%2 = 0) S1 ON S_FUL.ID = S1.ID - 1
INNER JOIN (SELECT S2.ID, S2.STUDENT FROM SEAT S2 WHERE S2.ID%2 != 0) S2 ON S_FUL.ID = S2.ID
UNION
SELECT S_FUL1.ID, IF(S_FUL1.ID%2 = 0, S3.STUDENT, S4.STUDENT ) AS SEAT FROM
Seat S_FUL1 INNER JOIN (SELECT S3.ID, S3.STUDENT FROM SEAT S3 WHERE S3.ID%2 != 0) S3 ON S_FUL1.ID = S3.ID + 1
LEFT JOIN (SELECT S4.ID, S4.STUDENT FROM SEAT S4 WHERE S4.ID%2 != 0) S4 ON S_FUL1.ID = S4.ID
) S5 ORDER BY S5.ID


SELECT T.ID, T.STUDENT
FROM (
    SELECT S3.*, MAX(ID) OVER () AS MX
    FROM Seat AS S3
) t
WHERE t.MX % 2 <> 0
ORDER BY t.ID DESC
LIMIT 1;

SELECT T.id, T.student FROM SEAT T
WHERE T.ID % 2 <> 0
ORDER BY t.ID DESC
LIMIT 1;

608 Tree Node https://leetcode.com/problems/tree-node/submissions/2040961463/

Table: Tree

+-------------+------+
| Column Name | Type |
+-------------+------+
| id          | int  |
| p_id        | int  |
+-------------+------+
id is the column with unique values for this table.
Each row of this table contains information about the id of a node and the id of its parent node in a tree.
The given structure is always a valid tree.


Each node in the tree can be one of three types:

"Leaf": if the node is a leaf node.
"Root": if the node is the root of the tree.
"Inner": If the node is neither a leaf node nor a root node.
Write a solution to report the type of each node in the tree.

SELECT T.id, IF(T.P_ID is Null,"Root",
                IF(T.id in (SELECT DISTINCT(TR.P_ID) AS P FROM TREE TR), "Inner", "Leaf")
                ) AS type from Tree T


1045. Customers Who Bought All Products
https://leetcode.com/problems/customers-who-bought-all-products/description/

Table: Customer

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| customer_id | int     |
| product_key | int     |
+-------------+---------+
This table may contain duplicates rows.
customer_id is not NULL.
product_key is a foreign key (reference column) to Product table.


Table: Product

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| product_key | int     |
+-------------+---------+
product_key is the primary key (column with unique values) for this table.


Write a solution to report the customer ids from the Customer table that bought all the products in the Product table.

Return the result table in any order.

The result format is in the following example.



Example 1:

Input:
Customer table:
+-------------+-------------+
| customer_id | product_key |
+-------------+-------------+
| 1           | 5           |
| 2           | 6           |
| 3           | 5           |
| 3           | 6           |
| 1           | 6           |
+-------------+-------------+
Product table:
+-------------+
| product_key |
+-------------+
| 5           |
| 6           |
+-------------+
Output:
+-------------+
| customer_id |
+-------------+
| 1           |
| 3           |
+-------------+
Explanation:
The customers who bought all the products (5 and 6) are customers with IDs 1 and 3.

SELECT C2.C1C AS customer_id FROM
    (
    SELECT C1.CC AS C1C, COUNT(C1.CC) AS TOTAL FROM
        (
        SELECT C.customer_id AS CC, C.product_key AS CP FROM Customer C GROUP BY CC, CP
        ) AS C1
    GROUP BY C1C
    ) AS C2
WHERE C2.TOTAL = (SELECT COUNT(*) AS TOTAL_PRODUCT FROM Product)

TWO VERSIONS
SELECT C2.C1C AS customer_id FROM
    (
    SELECT C1.CC AS C1C, COUNT(C1.CC) AS TOTAL FROM
        (
        SELECT C.customer_id AS CC, C.product_key AS CP FROM Customer C GROUP BY CC, CP
        ) AS C1
    GROUP BY C1C
                    HAVING TOTAL = (SELECT COUNT(*) FROM Product) -- PREFERRED
    ) AS C2
                    -- WHERE C2.TOTAL = (SELECT COUNT(*) FROM Product) -- BOTH WORK WELL

1148. Article Views I
https://leetcode.com/problems/article-views-i/description/

Table: Views

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| article_id    | int     |
| author_id     | int     |
| viewer_id     | int     |
| view_date     | date    |
+---------------+---------+
There is no primary key (column with unique values) for this table, the table may have duplicate rows.
Each row of this table indicates that some viewer viewed an article (written by some author) on some date.
Note that equal author_id and viewer_id indicate the same person.


Write a solution to find all the authors that viewed at least one of their own articles.

Return the result table sorted by id in ascending order.


SELECT DISTINCT(V.author_id) AS ID FROM VIEWS V WHERE V.author_id = V.viewer_id ORDER BY V.author_id



1050. Actors and Directors Who Cooperated At Least Three Times
https://leetcode.com/problems/actors-and-directors-who-cooperated-at-least-three-times/description/

Table: ActorDirector

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| actor_id    | int     |
| director_id | int     |
| timestamp   | int     |
+-------------+---------+
timestamp is the primary key (column with unique values) for this table.


Write a solution to find all the pairs (actor_id, director_id) where the actor has cooperated with the director at least three times.

SELECT CN.ACTOR_ID, CN.DIRECTOR_ID
FROM    (
        SELECT AD.ACTOR_ID, AD.DIRECTOR_ID, COUNT(*) AS OCCUR FROM ActorDirector AD GROUP BY AD.ACTOR_ID, AD.DIRECTOR_ID
        ) CN WHERE CN.OCCUR > 2

1068. Product Sales Analysis I https://leetcode.com/problems/product-sales-analysis-i/description/
SQL Schema
Pandas Schema
Table: Sales

+-------------+-------+
| Column Name | Type  |
+-------------+-------+
| sale_id     | int   |
| product_id  | int   |
| year        | int   |
| quantity    | int   |
| price       | int   |
+-------------+-------+
(sale_id, year) is the primary key (combination of columns with unique values) of this table.
product_id is a foreign key (reference column) to Product table.
Each row of this table shows a sale on the product product_id in a certain year.
Note that the price is per unit.


Table: Product

+--------------+---------+
| Column Name  | Type    |
+--------------+---------+
| product_id   | int     |
| product_name | varchar |
+--------------+---------+
product_id is the primary key (column with unique values) of this table.
Each row of this table indicates the product name of each product.


Write a solution to report the product_name, year, and price for each sale_id in the Sales table.

Return the resulting table in any order.

The result format is in the following example.


SELECT P.product_name, S.year, S.price
    FROM Sales as S
    JOIN Product P
    ON S.product_id = P.product_id;

1070. Product Sales Analysis III https://leetcode.com/problems/product-sales-analysis-iii/description/

Table: Sales

+-------------+-------+
| Column Name | Type  |
+-------------+-------+
| sale_id     | int   |
| product_id  | int   |
| year        | int   |
| quantity    | int   |
| price       | int   |
+-------------+-------+
(sale_id, year) is the primary key (combination of columns with unique values) of this table.
Each row records a sale of a product in a given year.
A product may have multiple sales entries in the same year.
Note that the per-unit price.

Write a solution to find all sales that occurred in the first year each product was sold.

For each product_id, identify the earliest year it appears in the Sales table.

Return all sales entries for that product in that year.

Return a table with the following columns: product_id, first_year, quantity, and price.
Return the result in any order.



Example 1:

Input:
Sales table:
+---------+------------+------+----------+-------+
| sale_id | product_id | year | quantity | price |
+---------+------------+------+----------+-------+
| 1       | 100        | 2008 | 10       | 5000  |
| 2       | 100        | 2009 | 12       | 5000  |
| 7       | 200        | 2011 | 15       | 9000  |
+---------+------------+------+----------+-------+

Output:
+------------+------------+----------+-------+
| product_id | first_year | quantity | price |
+------------+------------+----------+-------+
| 100        | 2008       | 10       | 5000  |
| 200        | 2011       | 15       | 9000  |
+------------+------------+----------+-------+

Solution
SELECT F.product_id, F.first_year, S2.quantity, S2.price  FROM
    (SELECT S.product_id, MIN(S.year) as first_year FROM SALES AS S GROUP BY S.product_id) AS F
    LEFT JOIN SALES AS S2 ON F.product_id = S2.product_id AND F.first_year = S2.year


1075. Project Employees I https://leetcode.com/problems/project-employees-i/description/

Table: Project

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| project_id  | int     |
| employee_id | int     |
+-------------+---------+
(project_id, employee_id) is the primary key of this table.
employee_id is a foreign key to Employee table.
Each row of this table indicates that the employee with employee_id is working on the project with project_id.


Table: Employee

+------------------+---------+
| Column Name      | Type    |
+------------------+---------+
| employee_id      | int     |
| name             | varchar |
| experience_years | int     |
+------------------+---------+
employee_id is the primary key of this table. It's guaranteed that experience_years is not NULL.
Each row of this table contains information about one employee.


Write an SQL query that reports the average experience years of all the employees for each project, rounded to 2 digits.

Return the result table in any order.

The query result format is in the following example.


SELECT F.project_id, ROUND(AVG(F.experience_years), 2) AS average_years
FROM
    (SELECT P.project_id, E.experience_years FROM PROJECT AS P JOIN EMPLOYEE AS E ON P.employee_id = E.employee_id) AS F
GROUP BY project_id


1084. Sales Analysis III
https://leetcode.com/problems/sales-analysis-iii/description/
Table: Product

+--------------+---------+
| Column Name  | Type    |
+--------------+---------+
| product_id   | int     |
| product_name | varchar |
| unit_price   | int     |
+--------------+---------+
product_id is the primary key (column with unique values) of this table.
Each row of this table indicates the name and the price of each product.
Table: Sales

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| seller_id   | int     |
| product_id  | int     |
| buyer_id    | int     |
| sale_date   | date    |
| quantity    | int     |
| price       | int     |
+-------------+---------+
This table can have duplicate rows.
product_id is a foreign key (reference column) to the Product table.
Each row of this table contains some information about one sale.


Write a solution to report the products that were only sold in the first quarter of 2019. That is, between 2019-01-01 and 2019-03-31 inclusive.

Return the result table in any order.

The result format is in the following example.



Example 1:

Input:
Product table:
+------------+--------------+------------+
| product_id | product_name | unit_price |
+------------+--------------+------------+
| 1          | S8           | 1000       |
| 2          | G4           | 800        |
| 3          | iPhone       | 1400       |
+------------+--------------+------------+
Sales table:
+-----------+------------+----------+------------+----------+-------+
| seller_id | product_id | buyer_id | sale_date  | quantity | price |
+-----------+------------+----------+------------+----------+-------+
| 1         | 1          | 1        | 2019-01-21 | 2        | 2000  |
| 1         | 2          | 2        | 2019-02-17 | 1        | 800   |
| 2         | 2          | 3        | 2019-06-02 | 1        | 800   |
| 3         | 3          | 4        | 2019-05-13 | 2        | 2800  |
+-----------+------------+----------+------------+----------+-------+
Output:
+-------------+--------------+
| product_id  | product_name |
+-------------+--------------+
| 1           | S8           |
+-------------+--------------+
Explanation:
The product with id 1 was only sold in the spring of 2019.
The product with id 2 was sold in the spring of 2019 but was also sold after the spring of 2019.
The product with id 3 was sold after spring 2019.
We return only product 1 as it is the product that was only sold in the spring of 2019.


SELECT DISTINCT(P.product_id), product_name FROM Product P
    RIGHT JOIN Sales S ON P.product_id = S.product_id
    WHERE S.sale_date >= '2019-01-01' AND S.sale_date < '2019-04-01' AND S.product_id NOT IN
    (
        SELECT SPS.product_id FROM Sales SPS WHERE SPS.sale_date < '2019-01-01' OR SPS.sale_date >= '2019-04-01'
    )

1141. User Activity for the Past 30 Days I
Solved
Easy
Topics
premium lock icon
Companies
SQL Schema
Pandas Schema
Table: Activity

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| user_id       | int     |
| session_id    | int     |
| activity_date | date    |
| activity_type | enum    |
+---------------+---------+
This table may have duplicate rows.
The activity_type column is an ENUM (category) of type ('open_session', 'end_session', 'scroll_down', 'send_message').
The table shows the user activities for a social media website.
Note that each session belongs to exactly one user.


Write a solution to find the daily active user count for a period of 30 days ending 2019-07-27 inclusively. A user was active on someday if they made at least one activity on that day.

Return the result table in any order.

The result format is in the following example.

Note: Any activity from ('open_session', 'end_session', 'scroll_down', 'send_message') will be considered valid activity for a user to be considered active on a day.



Example 1:

Input:
Activity table:
+---------+------------+---------------+---------------+
| user_id | session_id | activity_date | activity_type |
+---------+------------+---------------+---------------+
| 1       | 1          | 2019-07-20    | open_session  |
| 1       | 1          | 2019-07-20    | scroll_down   |
| 1       | 1          | 2019-07-20    | end_session   |
| 2       | 4          | 2019-07-20    | open_session  |
| 2       | 4          | 2019-07-21    | send_message  |
| 2       | 4          | 2019-07-21    | end_session   |
| 3       | 2          | 2019-07-21    | open_session  |
| 3       | 2          | 2019-07-21    | send_message  |
| 3       | 2          | 2019-07-21    | end_session   |
| 4       | 3          | 2019-06-25    | open_session  |
| 4       | 3          | 2019-06-25    | end_session   |
+---------+------------+---------------+---------------+
Output:
+------------+--------------+
| day        | active_users |
+------------+--------------+
| 2019-07-20 | 2            |
| 2019-07-21 | 2            |
+------------+--------------+
Explanation: Note that we do not care about days with zero active users.

SELECT S1.day, COUNT(S1.day) as active_users FROM
    (
    SELECT A.activity_date AS day, A.user_id as active_users
    FROM Activity as A
    GROUP BY A.activity_date, A.user_id
    HAVING A.activity_date <= '2019-07-27' AND A.activity_date > '2019-07-27' - INTERVAL 30 DAY
    ) S1
GROUP BY S1.day

1158. Market Analysis I
https://leetcode.com/problems/market-analysis-i/description/
Table: Users

+----------------+---------+
| Column Name    | Type    |
+----------------+---------+
| user_id        | int     |
| join_date      | date    |
| favorite_brand | varchar |
+----------------+---------+
user_id is the primary key (column with unique values) of this table.
This table has the info of the users of an online shopping website where users can sell and buy items.


Table: Orders

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| order_id      | int     |
| order_date    | date    |
| item_id       | int     |
| buyer_id      | int     |
| seller_id     | int     |
+---------------+---------+
order_id is the primary key (column with unique values) of this table.
item_id is a foreign key (reference column) to the Items table.
buyer_id and seller_id are foreign keys to the Users table.


Table: Items

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| item_id       | int     |
| item_brand    | varchar |
+---------------+---------+
item_id is the primary key (column with unique values) of this table.


Write a solution to find for each user, the join date and the number of orders they made as a buyer in 2019.

Return the result table in any order.

SELECT U1.user_id AS buyer_id, U1.join_date, IFNULL(S1.in_2019, 0) AS orders_in_2019
FROM USERS U1
LEFT JOIN
    (
    SELECT U.user_id, O.order_id, COUNT(O.order_id) AS in_2019 FROM USERS U
    LEFT JOIN ORDERS O ON U.user_id = O.buyer_id
    WHERE O.order_date < '2020-01-01' AND O.order_date >= '2019-01-01'
    GROUP BY U.user_id
    ) S1
ON U1.user_id = S1.user_id

1164. Product Price at a Given Date
https://leetcode.com/problems/product-price-at-a-given-date/description/

Table: Products

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| product_id    | int     |
| new_price     | int     |
| change_date   | date    |
+---------------+---------+
(product_id, change_date) is the primary key (combination of columns with unique values) of this table.
Each row of this table indicates that the price of some product was changed to a new price at some date.
Initially, all products have price 10.

Write a solution to find the prices of all products on the date 2019-08-16.

Return the result table in any order.

The result format is in the following example.



Example 1:

Input:
Products table:
+------------+-----------+-------------+
| product_id | new_price | change_date |
+------------+-----------+-------------+
| 1          | 20        | 2019-08-14  |
| 2          | 50        | 2019-08-14  |
| 1          | 30        | 2019-08-15  |
| 1          | 35        | 2019-08-16  |
| 2          | 65        | 2019-08-17  |
| 3          | 20        | 2019-08-18  |
+------------+-----------+-------------+
Output:
+------------+-------+
| product_id | price |
+------------+-------+
| 2          | 50    |
| 1          | 35    |
| 3          | 10    |
+------------+-------+

SELECT DISTINCT P1.product_id, IFNULL(P3.price, 10) AS price FROM Products AS P1
    LEFT JOIN
            (
            SELECT P2.product_id, P2.price from
                (
                SELECT DISTINCT product_id, new_price AS price, change_date from Products where change_date <='2019-08-16' ORDER BY change_date DESC
                ) AS P2 GROUP BY P2.product_id
            ) AS P3
    ON P1.product_id = P3.product_id


1174. Immediate Food Delivery II ----- IN PROGRESS
https://leetcode.com/problems/immediate-food-delivery-ii/description/

Table: Delivery

+-----------------------------+---------+
| Column Name                 | Type    |
+-----------------------------+---------+
| delivery_id                 | int     |
| customer_id                 | int     |
| order_date                  | date    |
| customer_pref_delivery_date | date    |
+-----------------------------+---------+
delivery_id is the column of unique values of this table.
The table holds information about food delivery to customers that make orders at some date and specify a preferred delivery date (on the same order date or after it).


If the customer's preferred delivery date is the same as the order date, then the order is called immediate; otherwise, it is called scheduled.

The first order of a customer is the order with the earliest order date that the customer made. It is guaranteed that a customer has precisely one first order.

Write a solution to find the percentage of immediate orders in the first orders of all customers, rounded to 2 decimal places.

The result format is in the following example.



Example 1:

Input:
Delivery table:
+-------------+-------------+------------+-----------------------------+
| delivery_id | customer_id | order_date | customer_pref_delivery_date |
+-------------+-------------+------------+-----------------------------+
| 1           | 1           | 2019-08-01 | 2019-08-02                  |
| 2           | 2           | 2019-08-02 | 2019-08-02                  |
| 3           | 1           | 2019-08-11 | 2019-08-12                  |
| 4           | 3           | 2019-08-24 | 2019-08-24                  |
| 5           | 3           | 2019-08-21 | 2019-08-22                  |
| 6           | 2           | 2019-08-11 | 2019-08-13                  |
| 7           | 4           | 2019-08-09 | 2019-08-09                  |
+-------------+-------------+------------+-----------------------------+
Output:
+----------------------+
| immediate_percentage |
+----------------------+
| 50.00                |
+----------------------+
Explanation:
The customer id 1 has a first order with delivery id 1 and it is scheduled.
The customer id 2 has a first order with delivery id 2 and it is immediate.
The customer id 3 has a first order with delivery id 5 and it is scheduled.
The customer id 4 has a first order with delivery id 7 and it is immediate.
Hence, half the customers have immediate first orders.

SELECT ROUND(I.IMMEDIATE*100/(T.TOTAL), 2) immediate_percentage  FROM
(
SELECT COUNT(*) IMMEDIATE FROM
(
    SELECT D.customer_id, MIN(D.order_date) FIRST_ODER, D.customer_pref_delivery_date FROM DELIVERY AS D GROUP BY D.customer_id
) D1 WHERE D1.customer_pref_delivery_date = D1.FIRST_ODER
) I,
(
SELECT COUNT(*) TOTAL FROM
(
SELECT DISTINCT(CUSTOMER_ID) FROM DELIVERY GROUP BY CUSTOMER_ID
) T1
) T


1179. Reformat Department Table PASSED
https://leetcode.com/problems/reformat-department-table/description/

able: Department

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| id          | int     |
| revenue     | int     |
| month       | varchar |
+-------------+---------+
In SQL,(id, month) is the primary key of this table.
The table has information about the revenue of each department per month.
The month has values in ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"].


Reformat the table such that there is a department id column and a revenue column for each month.

Return the result table in any order.

The result format is in the following example.



Example 1:

Input:
Department table:
+------+---------+-------+
| id   | revenue | month |
+------+---------+-------+
| 1    | 8000    | Jan   |
| 2    | 9000    | Jan   |
| 3    | 10000   | Feb   |
| 1    | 7000    | Feb   |
| 1    | 6000    | Mar   |
+------+---------+-------+
Output:
+------+-------------+-------------+-------------+-----+-------------+
| id   | Jan_Revenue | Feb_Revenue | Mar_Revenue | ... | Dec_Revenue |
+------+-------------+-------------+-------------+-----+-------------+
| 1    | 8000        | 7000        | 6000        | ... | null        |
| 2    | 9000        | null        | null        | ... | null        |
| 3    | null        | 10000       | null        | ... | null        |
+------+-------------+-------------+-------------+-----+-------------+
Explanation: The revenue from Apr to Dec is null.
Note that the result table has 13 columns (1 for the department id + 12 for the months).

Solution:
SELECT ID AS id,
MAX(CASE WHEN MONTH='JAN' THEN REVENUE ELSE null END) AS Jan_Revenue,
MAX(CASE WHEN MONTH='Feb' THEN REVENUE ELSE null END) AS Feb_Revenue,
MAX(CASE WHEN MONTH='Mar' THEN REVENUE ELSE null END) AS Mar_Revenue,
MAX(CASE WHEN MONTH='Apr' THEN REVENUE ELSE null END) AS Apr_Revenue,
MAX(CASE WHEN MONTH='May' THEN REVENUE ELSE null END) AS May_Revenue,
MAX(CASE WHEN MONTH='Jun' THEN REVENUE ELSE null END) AS Jun_Revenue,
MAX(CASE WHEN MONTH='Jul' THEN REVENUE ELSE null END) AS Jul_Revenue,
MAX(CASE WHEN MONTH='Aug' THEN REVENUE ELSE null END) AS Aug_Revenue,
MAX(CASE WHEN MONTH='Sep' THEN REVENUE ELSE null END) AS Sep_Revenue,
MAX(CASE WHEN MONTH='Oct' THEN REVENUE ELSE null END) AS Oct_Revenue,
MAX(CASE WHEN MONTH='Nov' THEN REVENUE ELSE null END) AS Nov_Revenue,
MAX(CASE WHEN MONTH='Dec' THEN REVENUE ELSE null END) AS Dec_Revenue
FROM DEPARTMENT GROUP BY ID


1193. Monthly Transactions I https://leetcode.com/problems/monthly-transactions-i/description/
partly correct

Table: Transactions

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| id            | int     |
| country       | varchar |
| state         | enum    |
| amount        | int     |
| trans_date    | date    |
+---------------+---------+
id is the primary key of this table.
The table has information about incoming transactions.
The state column is an enum of type ["approved", "declined"].


Write an SQL query to find for each month and country, the number of transactions and their total amount, the number of approved transactions and their total amount.

Return the result table in any order.

The query result format is in the following example.



Example 1:

Input:
Transactions table:
+------+---------+----------+--------+------------+
| id   | country | state    | amount | trans_date |
+------+---------+----------+--------+------------+
| 121  | US      | approved | 1000   | 2018-12-18 |
| 122  | US      | declined | 2000   | 2018-12-19 |
| 123  | US      | approved | 2000   | 2019-01-01 |
| 124  | DE      | approved | 2000   | 2019-01-07 |
+------+---------+----------+--------+------------+
Output:
+----------+---------+-------------+----------------+--------------------+-----------------------+
| month    | country | trans_count | approved_count | trans_total_amount | approved_total_amount |
+----------+---------+-------------+----------------+--------------------+-----------------------+
| 2018-12  | US      | 2           | 1              | 3000               | 1000                  |
| 2019-01  | US      | 1           | 1              | 2000               | 2000                  |
| 2019-01  | DE      | 1           | 1              | 2000               | 2000                  |
+----------+---------+-------------+----------------+--------------------+-----------------------+


SELECT CONCAT(YEAR(trans_date), '-', LPAD(MONTH(trans_date), 2, '0')) AS month,country, count(country) as trans_count, sum(state='approved') as approved_count, sum(amount) as trans_total_amount,
     SUM(CASE
        WHEN state = 'approved' THEN amount
        ELSE 0
        END) AS approved_total_amount
from Transactions group by country, YEAR(trans_date), MONTH(trans_date)

1211. Queries Quality and Percentage
https://leetcode.com/problems/queries-quality-and-percentage

Input:
Queries table:
+------------+-------------------+----------+--------+
| query_name | result            | position | rating |
+------------+-------------------+----------+--------+
| Dog        | Golden Retriever  | 1        | 5      |
| Dog        | German Shepherd   | 2        | 5      |
| Dog        | Mule              | 200      | 1      |
| Cat        | Shirazi           | 5        | 2      |
| Cat        | Siamese           | 3        | 3      |
| Cat        | Sphynx            | 7        | 4      |
+------------+-------------------+----------+--------+
Output:
+------------+---------+-----------------------+
| query_name | quality | poor_query_percentage |
+------------+---------+-----------------------+
| Dog        | 2.50    | 33.33                 |
| Cat        | 0.66    | 33.33                 |
+------------+---------+-----------------------+
Explanation:
Dog queries quality is ((5 / 1) + (5 / 2) + (1 / 200)) / 3 = 2.50
Dog queries poor_ query_percentage is (1 / 3) * 100 = 33.33

Cat queries quality equals ((2 / 5) + (3 / 3) + (4 / 7)) / 3 = 0.66
Cat queries poor_ query_percentage is (1 / 3) * 100 = 33.33

Solution

SELECT query_name,
    ROUND(SUM(RATING/POSITION)/COUNT(query_name), 2) AS quality,
    ROUND(100*sum(rating < 3)/COUNT(query_name), 2) AS poor_query_percentage
FROM QUERIES GROUP BY query_name
