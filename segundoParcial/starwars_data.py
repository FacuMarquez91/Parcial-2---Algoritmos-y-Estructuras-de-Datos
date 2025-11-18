
personajes = [
    {"nombre": "Luke Skywalker", "episodios": [4, 5, 6, 7, 8, 9]},
    {"nombre": "Darth Vader", "episodios": [3, 4, 5, 6]},
    {"nombre": "Yoda", "episodios": [1, 2, 3, 5, 6, 7, 8, 9]},
    {"nombre": "Boba Fett", "episodios": [5, 6]},
    {"nombre": "C-3PO", "episodios": [1, 2, 3, 4, 5, 6, 7, 8, 9]},
    {"nombre": "Leia", "episodios": [4, 5, 6, 7, 8, 9]},
    {"nombre": "Rey", "episodios": [7, 8, 9]},
    {"nombre": "Kylo Ren", "episodios": [7, 8, 9]},
    {"nombre": "Chewbacca", "episodios": [3, 4, 5, 6, 7, 8, 9]},
    {"nombre": "Han Solo", "episodios": [4, 5, 6, 7]},
    {"nombre": "R2-D2", "episodios": [1, 2, 3, 4, 5, 6, 7, 8, 9]},
    {"nombre": "BB-8", "episodios": [7, 8, 9]},
]


relaciones = [
  
    ("Luke Skywalker", "Darth Vader", 3),  
    ("Luke Skywalker", "Yoda", 4),
    ("Luke Skywalker", "C-3PO", 5),  
    ("Luke Skywalker", "Leia", 5), 
    ("Luke Skywalker", "Chewbacca", 4), 
    ("Luke Skywalker", "Han Solo", 3),  
    ("Luke Skywalker", "R2-D2", 6),  
    ("Luke Skywalker", "Rey", 2),  
    ("Luke Skywalker", "Kylo Ren", 2),  
    ("Luke Skywalker", "BB-8", 1), 
    
    
    ("Darth Vader", "Yoda", 2), 
    ("Darth Vader", "C-3PO", 4), 
    ("Darth Vader", "Leia", 3),  
    ("Darth Vader", "Chewbacca", 2),  
    ("Darth Vader", "Han Solo", 2), 
    ("Darth Vader", "R2-D2", 4),  
    ("Darth Vader", "Boba Fett", 2),  
    
    # Yoda
    ("Yoda", "C-3PO", 6), 
    ("Yoda", "R2-D2", 7),  
    ("Yoda", "Chewbacca", 4), 
    ("Yoda", "Leia", 3), 
    ("Yoda", "Rey", 2),  
    
    
    ("C-3PO", "Leia", 6),  
    ("C-3PO", "R2-D2", 9), 
    ("C-3PO", "Chewbacca", 6),  
    ("C-3PO", "Han Solo", 4),
    ("C-3PO", "Rey", 2),  
    ("C-3PO", "Kylo Ren", 1),  
    ("C-3PO", "BB-8", 3),  
    ("C-3PO", "Boba Fett", 1), 
    
 
    ("Leia", "Han Solo", 4),  
    ("Leia", "Chewbacca", 5),  
    ("Leia", "R2-D2", 6),  
    ("Leia", "Rey", 2),  
    ("Leia", "Kylo Ren", 3),  
    ("Leia", "BB-8", 3),  
    
   
    ("R2-D2", "Chewbacca", 6),  
    ("R2-D2", "Han Solo", 3),  
    ("R2-D2", "Rey", 3),  
    ("R2-D2", "Kylo Ren", 2),  
    ("R2-D2", "BB-8", 3), 
    ("R2-D2", "Boba Fett", 1), 
    

    ("Chewbacca", "Han Solo", 4),  
    ("Chewbacca", "Rey", 3), 
    ("Chewbacca", "Kylo Ren", 2),  
    ("Chewbacca", "BB-8", 3),  
    
 
    ("Han Solo", "Boba Fett", 2),  
    

    ("Rey", "Kylo Ren", 3),  
    ("Rey", "BB-8", 3),  
    

    ("Kylo Ren", "BB-8", 2), 
]
