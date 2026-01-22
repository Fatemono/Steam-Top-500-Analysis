SELECT Name, `Peak CCU`, Positive, Price
FROM games
ORDER BY `Peak CCU` DESC
LIMIT 10;
SELECT Name, Positive, Negative, (`Positive` + `Negative`) AS Total_Reviews, ROUND(Positive / (Positive + Negative) * 100, 1) AS Positive_Percent
FROM games
ORDER BY Positive DESC
LIMIT 10;
SELECT Genres, AVG(`Peak CCU`) AS avg_peak_ccu, COUNT(*) AS games_count
FROM games
GROUP BY Genres
ORDER BY avg_peak_ccu DESC
LIMIT 15;
SELECT Name, `Peak CCU`, Positive
FROM games
WHERE Price = 0
ORDER BY `Peak CCU` DESC
LIMIT 20;
SELECT Name, `Release date`, Positive, `Peak CCU`
FROM games
WHERE `Release date` LIKE '%2025%'
ORDER BY Positive DESC
LIMIT 20;
SELECT Name, Positive, Negative, ROUND(Positive / (Positive + Negative) * 100, 1) AS Positive_Percent
FROM games
WHERE (Positive + Negative) > 10000
ORDER BY Positive_Percent DESC
LIMIT 20;