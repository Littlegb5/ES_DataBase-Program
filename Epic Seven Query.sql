INSERT INTO heros (Heros_name, Heros_element, Heros_roll, Heros_rank) VALUES 
('Judith','Fire','Thief',4);

Select * from heros;

Select Heros_name, Heros_roll, Heros_rank 
From heros
Where Heros_element Like 'Light';