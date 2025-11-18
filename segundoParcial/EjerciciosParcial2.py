from tree import BinaryTree
from queue_ import Queue
from list_ import List
from graph import Graph
from heap import HeapMax
from stack import Stack
from heap import HeapMin
from pokemon_data import pokemons_data, JOLTEON_TYPE, LYCANROC_TYPE, TYRANTRUM_TYPE
from starwars_data import personajes, relaciones



arbol_nombre = BinaryTree()
arbol_numero = BinaryTree()
arbol_tipo = BinaryTree()


print("CARGA DE POKEMONS")

for pokemon in pokemons_data:
    arbol_nombre.insert(pokemon["nombre"], pokemon)
    arbol_numero.insert(pokemon["numero"], pokemon)
    for tipo in pokemon["tipos"]:
        arbol_tipo.insert(tipo, pokemon)

print(f" la cantidad de pokemons cargados es de:  {len(pokemons_data)}")


print("\n")
print("busqueda por numero")
buscar_por_numero = 4
print(f"pokemon nro: {buscar_por_numero}")
resultado = arbol_numero.search(buscar_por_numero)

if resultado is not None:
    pokemon = resultado.other_values
    print(f"nombre de pokemon:{pokemon['nombre']}")
    print(f"tipos: {pokemon['tipos']}")
    print(f"numero de pokemon:{pokemon['numero']}")
    print(f"megaevolucion:{pokemon['megaevolucion']}")
    print(f"gigamax: {pokemon["gigamax"]}")
else:
    print(f"no se encontro pokemon con el numero buscado")



def buscar_por_proximidad(arbol_nombre, caracteres):
    if len(caracteres) < 3:
        print("Por favor ingresa al menos 3 caracteres")
        return []
    
    resultados = []
    


    print("\n")
    print("buscar pokemon por proximidad")
    def __buscar_pokemon(nodo, caracteres):
        if nodo is not None:
            if nodo.value.lower().startswith(caracteres.lower()):
                resultados.append(nodo)
            
            __buscar_pokemon(nodo.left, caracteres)
            __buscar_pokemon(nodo.right, caracteres)
    __buscar_pokemon(arbol_nombre.root, caracteres)
    
    if resultados:
        print(f"Pokemon que empiezan con '{caracteres}':")
        
        for nodo_pokemon in resultados:
            pokemon = nodo_pokemon.other_values
            print(f"nombre de pokemon:{pokemon['nombre']}")
            print(f"tipos: {pokemon['tipos']}")
            print(f"numero de pokemon:{pokemon['numero']}")
            print(f"megaevolucion:{pokemon['megaevolucion']}")
            print(f"gigamax: {pokemon["gigamax"]}")
            
    else:
        print(f"No se encontraron Pokémon que empiecen con '{caracteres}'")
    
    return resultados

buscar_por_proximidad(arbol_nombre, "Pik")


print("\n")
print("buscar pokemon por tipo")
tipos_buscados = ["fantasma", "fuego", "acero", "electrico"]

for tipo in tipos_buscados:
    for pokemon in pokemons_data:
        if tipo in pokemon["tipos"]:
            print(f"nombre: {pokemon['nombre']} - tipo: {pokemon['tipos']}")



print("\n")
print("listado ascendete por numero")

arbol_numero.in_order()

print("\n")
print("listado ascendete por nombre")

arbol_nombre.in_order()

print("\n")
print("listado por nivel")
arbol_nombre.by_level()

print("\n")
print("pokemons debiles frente a Jolteon, Lycanroc y Tyrantrum ")
#busca a los pokemons que son debiles ante los tipos de los pokemons pedidos en el item
tipos_atacantes = ["electrico", "roca", "dragon"]

def mostrar_debiles_raiz(tree, tipos_atacante):
    def __mostrar_debiles(root, tipos_atacante):
        if root is not None:
            __mostrar_debiles(root.left, tipos_atacante)
          
            for debilidad in root.other_values['debilidades']:
                if debilidad in tipos_atacante:
                    print(f"{root.value} es debil contra {debilidad}")
                    break
            __mostrar_debiles(root.right, tipos_atacante)

    if tree.root is not None:
        __mostrar_debiles(tree.root, tipos_atacante)


mostrar_debiles_raiz(arbol_nombre, tipos_atacantes)

print("\n")
print("pokemones por tipos y cantidad")
def contar_tipos(pokemons_data):

    contador = {}
    
    for pokemon in pokemons_data:
        for tipo in pokemon['tipos']:
            contador[tipo] = contador.get(tipo, 0) + 1
    
    for tipo, cantidad in sorted(contador.items()):
        print(f"tipo: {tipo} - cantidad de pokemones: {cantidad}")
    
    return contador


contar_tipos(pokemons_data)


print("\n")
print("pokemones con megaevolucion")
def contar_megaevoluciones(pokemons_data):
    contador = 0
    for pokemon in pokemons_data:
        if pokemon['megaevolucion']:
            contador += 1
    print(f"Los pokemons con megaevolucion son: {contador}")

contar_megaevoluciones(pokemons_data)


print("\n")
print("pokemones con forma gigamax")
def contar_megaevoluciones(pokemons_data):
    contador = 0
    for pokemon in pokemons_data:
        if pokemon['gigamax']:
            contador += 1
    print(f"Los pokemons con gigamax son: {contador}")

contar_megaevoluciones(pokemons_data)









#EJERCICIO 2


print("\n")
star_wars_graph = Graph(is_directed=False)

# 1. Cargar personajes
print(" CARGA DE PERSONAJES ")
for personaje_data in personajes:
    star_wars_graph.insert_vertex(personaje_data['nombre'])
    print(f"Personaje: {personaje_data['nombre']}")

# 2. Cargar relaciones (aristas)
print("\n CARGA DE RELACIONES")
for origen, destino, episodios in relaciones:
    star_wars_graph.insert_edge(origen, destino, episodios)
    print(f"Relacion: {origen} y {destino} ({episodios} episodios)")


print("\n")
print(f"ARBOL DE EXPANSION MINIMA")
def arbol_expansion_minima_desde(grafo, personajes_inicio):
    
    for personaje in personajes_inicio:
        print(f"\nDesde {personaje}")
        expansion_tree = grafo.kruskal(personaje)
        
        if isinstance(expansion_tree, list):
            expansion_tree = expansion_tree[0] if expansion_tree else ""
        
        if expansion_tree:
            print(f"Arbol de expansion: {expansion_tree}")
        else:
            print("No se pudo generar el arbol de expansion")

personajes = ["C-3PO", "Yoda", "Leia"]
arbol_expansion_minima_desde(star_wars_graph, personajes)


print("\n")
print(f"MAXIMO DE EPISODIOS COMPARTIDOS")
def maximo_episodios_compartidos(grafo):
    
    max_episodios = 0
    pares_maximos = []
    

    for vertice in grafo:
        for edge in vertice.edges:
            if edge.weight > max_episodios:
                max_episodios = edge.weight
                pares_maximos = [(vertice.value, edge.value)]
            elif edge.weight == max_episodios:
                pares_maximos.append((vertice.value, edge.value))
    
    pares_unicos = []
    for par in pares_maximos:
        if (par[1], par[0]) not in pares_unicos and par not in pares_unicos:
            pares_unicos.append(par)
    
    print(f"Numero maximo de episodios compartidos: {max_episodios}")
    for par in pares_unicos:
        print(f"Pares de personajes con este numero:{par[0]} y {par[1]}")
    
    return max_episodios, pares_unicos

max_episodios, pares = maximo_episodios_compartidos(star_wars_graph)


print("\n")
print("EL ITEM QUE PIDE CARGAR ALGUNOS DE LOS PERSONAJES, YA ESTÁ CUMPLIDO AL PRINCIPIO EN LA CARGA DE TODOS ELLOS.")


print("\n")
print("CAMINO MAS CORTO DESDE C-3PO a R2-D2 Y DESDE Yoda a Darth Vader")
def camino_mas_corto(grafo, origen, destino):

    path = grafo.dijkstra(origen)
    
    if path.size() > 0:
        camino_completo = []
        peso_total = None
        temp_destino = destino
        
        temp_stack = []
        while path.size() > 0:
            temp_stack.append(path.pop())
        
        for nodo in temp_stack:
            if nodo[0] == temp_destino:
                if peso_total is None:
                    peso_total = nodo[1]
                camino_completo.append(nodo[0])
                temp_destino = nodo[2]
                if temp_destino is None:
                    break
        
        camino_completo.reverse()
        
        if camino_completo and peso_total is not None:
            print(f"{origen} -> {destino}: {''.join(camino_completo)} (Episodios: {peso_total})")


camino_mas_corto(star_wars_graph, "C-3PO", "R2-D2")
camino_mas_corto(star_wars_graph,  "Darth Vader", "Yoda")



print("\n")
print(f" PERSONAJES EN LOS 9 EPISODIOS")
def personajes_en_nueve_episodios():

    from starwars_data import personajes # tuve que importar de nuevo personajes porque no me lo toma como que ya está importado para este ejercicio
    
    for personaje in personajes:
        if len(personaje['episodios']) == 9:
            print(f"{personaje['nombre']}")
    
    return [p['nombre'] for p in personajes if len(p['episodios']) == 9]

personajes_9_episodios = personajes_en_nueve_episodios()

