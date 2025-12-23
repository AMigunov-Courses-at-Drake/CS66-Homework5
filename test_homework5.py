import unittest
from entities import Hero
from world_graph import build_world
from skill_tree import SkillTree
from utils import get_tactical_report, load_game_data

class TestAssignment5(unittest.TestCase):

    def setUp(self):
        # We load the REAL data just like the game does
        # This makes the tests dependent on game_data.json existing
        self.real_data = load_game_data("game_data.json")

        # But there is some stuff I want to test in isolation, so I create a small set of enemies 
        self.test_enemies = [
            {"name": "Boss", "hp": 100, "attack": 20, "speed": 5},
            {"name": "Grunt", "hp": 10, "attack": 5, "speed": 10},
            {"name": "Henchman", "hp": 50, "attack": 10, "speed": 8}
        ]


    # Test graph/world behavior

    def test_graph_nodes_creation(self):
        """Test if build_world creates the correct number of nodes from JSON."""
        # We pass the real location dictionary from the JSON
        world = build_world()
        
        # Based on the given JSON file, we expect: Forest, Cave, Town, City, Desert, Mountains
        self.assertTrue(len(world.locations) >= 6)

    # Test skill tree functionality

    def test_skill_tree_structure(self):
        # Using real skill data
        tree = SkillTree(self.real_data['assets']['skills'])
        
        # 'Fireball' should have parent 'Focus'
        self.assertIsNotNone(tree.nodes["Fireball"].parent_node)
        self.assertEqual(tree.nodes["Fireball"].parent_node.name, "Focus")

    def test_can_unlock_logic(self):
        tree = SkillTree(self.real_data['assets']['skills'])
        
        # 1. Root skill (Focus) should be unlockable immediately
        unlocked = []
        self.assertTrue(tree.can_unlock("Focus", unlocked))
        
        # 2. Child skill (Fireball) should FAIL if Focus is missing
        self.assertFalse(tree.can_unlock("Fireball", unlocked))
        
        # 3. Child skill (Fireball) should SUCCEED if Focus is present
        unlocked = ["Focus"]
        self.assertTrue(tree.can_unlock("Fireball", unlocked))
        
        # 4. Grandchild skill (Meteor) needs Fireball (and implicitly Focus)
        unlocked_advanced = ["Focus", "Fireball"]
        self.assertTrue(tree.can_unlock("Meteor", unlocked_advanced))

    # Test sorting functionality and tactical report generation

    def test_tactical_report_sorts_by_hp(self):
        # We use the isolated test list here (look above for it) so we know the exact expected order
        report = get_tactical_report(self.test_enemies, "hp")
        
        grunt_idx = report.find("Grunt") 
        mid_idx = report.find("Henchman")     
        boss_idx = report.find("Boss")   
        
        self.assertNotEqual(grunt_idx, -1)
        self.assertLess(grunt_idx, mid_idx)
        self.assertLess(mid_idx, boss_idx)

    def test_tactical_report_sorts_by_speed(self):
        # Assume sort is ascending (small to large)
        report = get_tactical_report(self.test_enemies, "speed")
        
        boss_idx = report.find("Boss")   # Speed 5
        mid_idx = report.find("Henchman")     # Speed 8
        grunt_idx = report.find("Grunt") # Speed 10
        
        self.assertLess(boss_idx, mid_idx)
        self.assertLess(mid_idx, grunt_idx)

    #Test entities' (hero and enemy) behavior. 

    def test_hero_creation_from_real_data(self):
        # Test that the Hero class correctly processes the real JSON structure
        stats = self.real_data['assets']['base_stats']
        hero = Hero("TestHero", stats)
        
        self.assertEqual(hero.hp, 100)
        self.assertEqual(hero.speed, 10)
        self.assertEqual(hero.inventory, [])
        self.assertIsNone(hero.location)

if __name__ == '__main__':
    unittest.main()