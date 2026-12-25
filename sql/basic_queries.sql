
-- ============================================================
-- FOOTBALL PERFORMANCE INTELLIGENCE LAB
-- COMPLETE SQL PRACTICE LIBRARY
-- Database: football_analytics.db
-- Match: Barcelona vs Real Madrid
-- Total Queries: 34
-- ============================================================


-- ============================================================
-- SECTION 1: SQL FUNDAMENTALS
-- ============================================================

-- QUERY 1: SELECT
SELECT *
FROM match_summary;


-- QUERY 2: WHERE
SELECT *
FROM match_summary
WHERE Team = 'Barcelona';


-- QUERY 3: ORDER BY
SELECT Team, Shots
FROM match_summary
ORDER BY Shots DESC;


-- ============================================================
-- SECTION 2: AGGREGATE FUNCTIONS
-- ============================================================

-- QUERY 4: SUM
SELECT SUM(Shots) AS Total_Shots
FROM match_summary;


-- QUERY 5: GROUP BY
SELECT
    Team,
    SUM(Passes) AS Total_Passes
FROM match_summary
GROUP BY Team;


-- QUERY 6: AVG
SELECT AVG(Passing_Accuracy) AS Average_Accuracy
FROM passing_accuracy;


-- QUERY 7: ROUND
SELECT ROUND(AVG(Passing_Accuracy), 2)
       AS Average_Accuracy
FROM passing_accuracy;


-- QUERY 8: COUNT
SELECT COUNT(*) AS Total_Teams
FROM match_summary;


-- QUERY 9: MIN AND MAX
SELECT
    MIN(Shots) AS Minimum_Shots,
    MAX(Shots) AS Maximum_Shots
FROM match_summary;


-- QUERY 10: HAVING
SELECT
    Team,
    SUM(Shots) AS Total_Shots
FROM match_summary
GROUP BY Team
HAVING SUM(Shots) > 10;


-- ============================================================
-- SECTION 3: SQL JOINS
-- ============================================================

-- QUERY 11: INNER JOIN
SELECT
    m.Team,
    m.Passes,
    p.Passing_Accuracy
FROM match_summary AS m
INNER JOIN passing_accuracy AS p
ON m.Team = p.Team;


-- QUERY 12: LEFT JOIN
SELECT
    m.Team,
    m.Shots,
    p.Passing_Accuracy
FROM match_summary AS m
LEFT JOIN passing_accuracy AS p
ON m.Team = p.Team;


-- ============================================================
-- SECTION 4: COMMON TABLE EXPRESSIONS (CTE)
-- ============================================================

-- QUERY 13: Basic CTE
WITH TeamShots AS (
    SELECT
        Team,
        SUM(Shots) AS Total_Shots
    FROM match_summary
    GROUP BY Team
)
SELECT *
FROM TeamShots
ORDER BY Total_Shots DESC
LIMIT 1;


-- QUERY 14: Multiple-column CTE
WITH TeamPerformance AS (
    SELECT
        Team,
        SUM(Passes) AS Total_Passes,
        SUM(Shots) AS Total_Shots,
        SUM(Goals) AS Total_Goals
    FROM match_summary
    GROUP BY Team
)
SELECT *
FROM TeamPerformance
ORDER BY Total_Passes DESC;


-- QUERY 15: CTE WITH FILTERING
WITH TeamPerformance AS (
    SELECT
        Team,
        SUM(Shots) AS Total_Shots
    FROM match_summary
    GROUP BY Team
)
SELECT *
FROM TeamPerformance
WHERE Total_Shots > 10;


-- QUERY 16: CTE WITH JOIN
WITH TeamStats AS (
    SELECT
        Team,
        Passes,
        Shots
    FROM match_summary
)
SELECT
    t.Team,
    t.Passes,
    t.Shots,
    p.Passing_Accuracy
FROM TeamStats AS t
INNER JOIN passing_accuracy AS p
ON t.Team = p.Team;


-- ============================================================
-- SECTION 5: ADVANCED JOINS
-- ============================================================

-- QUERY 17: JOIN ALL THREE TABLES
SELECT
    m.Team,
    m.Total_Events,
    m.Passes,
    m.Shots,
    p.Passing_Accuracy
FROM match_summary AS m
INNER JOIN passing_accuracy AS p
ON m.Team = p.Team;


-- QUERY 18: SELF JOIN
SELECT
    a.Team AS Team_One,
    b.Team AS Team_Two,
    a.Shots AS Team_One_Shots,
    b.Shots AS Team_Two_Shots
FROM match_summary AS a
INNER JOIN match_summary AS b
ON a.Team < b.Team;


-- QUERY 19: CROSS JOIN
SELECT
    m.Team,
    e."Event Type"
FROM match_summary AS m
CROSS JOIN event_summary AS e
LIMIT 10;


-- ============================================================
-- SECTION 6: SUBQUERIES
-- ============================================================

-- QUERY 20: TEAM WITH ABOVE-AVERAGE SHOTS
SELECT Team, Shots
FROM match_summary
WHERE Shots > (
    SELECT AVG(Shots)
    FROM match_summary
);


-- QUERY 21: TEAM WITH HIGHEST PASSING ACCURACY
SELECT Team, Passing_Accuracy
FROM passing_accuracy
WHERE Passing_Accuracy = (
    SELECT MAX(Passing_Accuracy)
    FROM passing_accuracy
);


-- QUERY 22: EVENTS ABOVE AVERAGE FREQUENCY
SELECT
    "Event Type",
    Count
FROM event_summary
WHERE Count > (
    SELECT AVG(Count)
    FROM event_summary
)
ORDER BY Count DESC;


-- ============================================================
-- SECTION 7: CASE STATEMENTS
-- ============================================================

-- QUERY 23: CLASSIFY SHOOTING PERFORMANCE
SELECT
    Team,
    Shots,
    CASE
        WHEN Shots >= 15 THEN 'High'
        WHEN Shots >= 10 THEN 'Medium'
        ELSE 'Low'
    END AS Shooting_Performance
FROM match_summary;


-- QUERY 24: CLASSIFY PASSING ACCURACY
SELECT
    Team,
    Passing_Accuracy,
    CASE
        WHEN Passing_Accuracy >= 90 THEN 'Excellent'
        WHEN Passing_Accuracy >= 85 THEN 'Good'
        ELSE 'Needs Improvement'
    END AS Passing_Performance
FROM passing_accuracy;


-- ============================================================
-- SECTION 8: WINDOW FUNCTIONS
-- ============================================================

-- QUERY 25: ROW NUMBER
SELECT
    Team,
    Shots,
    ROW_NUMBER() OVER (
        ORDER BY Shots DESC
    ) AS Shot_Rank
FROM match_summary;


-- QUERY 26: RANK
SELECT
    Team,
    Passing_Accuracy,
    RANK() OVER (
        ORDER BY Passing_Accuracy DESC
    ) AS Accuracy_Rank
FROM passing_accuracy;


-- QUERY 27: DENSE RANK
SELECT
    Team,
    Passes,
    DENSE_RANK() OVER (
        ORDER BY Passes DESC
    ) AS Pass_Rank
FROM match_summary;


-- QUERY 28: RUNNING TOTAL
SELECT
    Team,
    Shots,
    SUM(Shots) OVER (
        ORDER BY Shots DESC
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW
    ) AS Running_Total_Shots
FROM match_summary;


-- ============================================================
-- SECTION 9: STRING AND DATE FUNCTIONS
-- ============================================================

-- QUERY 29: UPPER AND LOWER
SELECT
    Team,
    UPPER(Team) AS Upper_Team,
    LOWER(Team) AS Lower_Team
FROM match_summary;


-- QUERY 30: LENGTH AND SUBSTR
SELECT
    Team,
    LENGTH(Team) AS Team_Name_Length,
    SUBSTR(Team, 1, 3) AS Short_Name
FROM match_summary;


-- QUERY 31: TRIM
SELECT
    TRIM('  Football Analytics  ') AS Clean_Text;


-- QUERY 32: DATE FUNCTIONS
SELECT
    DATE('now') AS Current_Date,
    STRFTIME('%Y', 'now') AS Current_Year;


-- ============================================================
-- SECTION 10: FOOTBALL ANALYTICS CHALLENGES
-- ============================================================

-- QUERY 33: COMPLETE TEAM PERFORMANCE REPORT
SELECT
    m.Team,
    m.Total_Events,
    m.Passes,
    m.Shots,
    m.Goals,
    p.Passing_Accuracy,
    CASE
        WHEN p.Passing_Accuracy >= 90 THEN 'Excellent'
        WHEN p.Passing_Accuracy >= 85 THEN 'Good'
        ELSE 'Average'
    END AS Passing_Status
FROM match_summary AS m
INNER JOIN passing_accuracy AS p
ON m.Team = p.Team
ORDER BY m.Shots DESC;


-- QUERY 34: FOOTBALL PERFORMANCE SUMMARY
SELECT
    COUNT(*) AS Total_Teams,
    SUM(Total_Events) AS Total_Events,
    SUM(Passes) AS Total_Passes,
    SUM(Shots) AS Total_Shots,
    SUM(Goals) AS Total_Goals,
    ROUND(
        AVG(Passing_Accuracy), 2
    ) AS Average_Passing_Accuracy
FROM match_summary
INNER JOIN passing_accuracy
ON match_summary.Team = passing_accuracy.Team;


-- ============================================================
-- END OF SQL PRACTICE LIBRARY
-- TOTAL: 34 QUERIES
-- ============================================================
