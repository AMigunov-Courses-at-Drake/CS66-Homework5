from utils import load_game_data

class Location:
    def __init__(self, name, description, enemies, x, y):
        self.name = name
        self.description = description
        self.x = x
        self.y = y
        self.enemies = enemies
        # Adjacency List (see add_connection)
        self.connections = {} 

    def add_connection(self, direction, target_location, distance):
        self.connections[direction] = {
            "target": target_location, 
            "distance": distance
        }

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return self.name

class World:
    def __init__(self):
        self.locations = {} 
        # Grid boundaries in case you want to use coordinates to draw the World map
        self.min_x = 0
        self.max_x = 0
        self.min_y = 0
        self.max_y = 0

    def add_node(self, location):
        self.locations[location.name] = location
        # Update map boundaries
        self.min_x = min(self.min_x, location.x)
        self.max_x = max(self.max_x, location.x)
        self.min_y = min(self.min_y, location.y)
        self.max_y = max(self.max_y, location.y)

    def add_edge(self, source_name, direction, target_name, distance=1):
        if source_name in self.locations and target_name in self.locations:
            source = self.locations[source_name]
            target = self.locations[target_name]
            source.add_connection(direction, target, distance)
            
            # For the map to look right, ensure x/y align with direction
            # (We won't enforce it programmatically here, but whatever you do in build_world must match)

    def __str__(self):
        return "" # Implement a method to print the world's map or details. Many ways to do this, up to you.

"""TODO: Implement this function.

Defines the whole world! All the places, how they are accessible from each other or aren't, etc."""
def build_world():
    world = World()

    # You should load Locations out of the .json file, then build a graph (World).
    # Locations have (x,y) coordinates now.
    # (0,0) could be the center. North is +y, East is +x
    # The coordinates in the json file's locations should match this scheme, and if you choose to implement __str__ above, it could look very nice with some effort and can use these coordinates. But that is the only reason they are included. You do not *have* to stress over this - it's a minor detail, but do make sure you
    # corretly put the coordiante information onto the Location object when you make it.
    # Note also that locations include information about enemies.
    # You should pull all this info out and put it into a Location object, and then you can decide for yourself how you want locations to connect to each other. Establish those connections with the add_connection function above.

    #A start:
    location_data = load_game_data("game_data.json")["assets"]["locations"]
    
    for name, loc in location_data.items(): # Don't know what the loc object looks like? Guess what I'm going to tell you that you should do.
        pass # TODO

    # Next, define the connections (your call! but if you plan to build the map, connections should match coordinate info. You can feel free to modify the JSON file to align with your connetion schema).
    #TODO

    return world