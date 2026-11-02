import unittest
from parkinglot import Solution


class Helper:
    """Simple helper that mimics helper.print / helper.println used by Solution."""
    def __init__(self, verbose=False):
        self.verbose = verbose
        self.logs = []

    def println(self, msg):
        self.logs.append(str(msg))
        if self.verbose:
            print(msg)

    def print(self, msg):
        self.logs.append(str(msg))
        if self.verbose:
            print(msg, end="")


def make_solution(parking):
    sol = Solution()
    sol.init(Helper(), parking)
    return sol


# The example grid used throughout the problem statement (1 floor, 4x4)
SINGLE_FLOOR = [[
    [4, 4, 2, 2],
    [2, 4, 2, 0],
    [0, 2, 2, 2],
    [4, 4, 4, 0]
]]


class TestInitAndFreeSpotsCount(unittest.TestCase):
    def test_initial_counts_single_floor(self):
        sol = make_solution(SINGLE_FLOOR)
        self.assertEqual(sol.get_free_spots_count(0, 2), 7)
        self.assertEqual(sol.get_free_spots_count(0, 4), 6)

    def test_free_spots_count_unknown_vehicle_type_returns_zero(self):
        sol = make_solution(SINGLE_FLOOR)
        self.assertEqual(sol.get_free_spots_count(0, 6), 0)

    def test_multi_floor_init_counts(self):
        parking = [
            [[4, 4], [2, 0]],   # floor 0: two 4w, one 2w, one inactive
            [[2, 2], [2, 4]],   # floor 1: three 2w, one 4w
        ]
        sol = make_solution(parking)
        self.assertEqual(sol.get_free_spots_count(0, 4), 2)
        self.assertEqual(sol.get_free_spots_count(0, 2), 1)
        self.assertEqual(sol.get_free_spots_count(1, 2), 3)
        self.assertEqual(sol.get_free_spots_count(1, 4), 1)


class TestParkStrategyZero(unittest.TestCase):
    """parkingStrategy = 0 -> lowest (floor, row, col) index first."""

    def test_park_returns_lowest_index_spot(self):
        sol = make_solution(SINGLE_FLOOR)
        # First free 4-wheeler spot in row-major order is (0,0,0)
        spot_id = sol.park(4, "bh001", "tkt001", 0)
        self.assertEqual(spot_id, "0-0-0")

    def test_park_two_wheeler_matches_problem_example(self):
        sol = make_solution(SINGLE_FLOOR)
        spot_id = sol.park(2, "bh234", "tkt4534", 0)
        self.assertEqual(spot_id, "0-0-2")

    def test_sequential_parks_fill_in_row_major_order(self):
        sol = make_solution(SINGLE_FLOOR)
        expected_order = ["0-0-2", "0-0-3", "0-1-0", "0-1-2", "0-2-1", "0-2-2", "0-2-3"]
        actual = [sol.park(2, f"veh{i}", f"tkt{i}", 0) for i in range(len(expected_order))]
        self.assertEqual(actual, expected_order)

    def test_park_across_multiple_floors_lowest_floor_wins(self):
        parking = [
            [[0, 0]],   # floor 0: no active spots
            [[4, 4]],   # floor 1: two 4w spots
        ]
        sol = make_solution(parking)
        spot_id = sol.park(4, "v1", "t1", 0)
        self.assertEqual(spot_id, "1-0-0")

    def test_park_no_space_returns_empty_string(self):
        parking = [[[2]]]
        sol = make_solution(parking)
        sol.park(2, "v1", "t1", 0)
        spot_id = sol.park(2, "v2", "t2", 0)
        self.assertEqual(spot_id, "")

    def test_park_wrong_vehicle_type_returns_empty_string(self):
        parking = [[[2, 2]]]
        sol = make_solution(parking)
        spot_id = sol.park(4, "v1", "t1", 0)
        self.assertEqual(spot_id, "")


class TestParkStrategyOne(unittest.TestCase):
    """parkingStrategy = 1 -> floor with max free spots for that vehicle type,
    ties broken by lowest floor index."""

    def test_floor_with_more_free_spots_chosen(self):
        parking = [
            [[4, 4]],          # floor 0: 2 free 4w spots
            [[4, 4, 4]],       # floor 1: 3 free 4w spots
            [[4, 4, 4]],       # floor 3 in problem example naming, here floor 2: 3 free 4w spots
        ]
        sol = make_solution(parking)
        spot_id = sol.park(4, "v1", "t1", 1)
        # floor 1 and floor 2 are tied at 3 free spots; floor 1 (lower index) should win
        self.assertEqual(spot_id, "1-0-0")

    def test_matches_problem_statement_example(self):
        # floor0: 2 free 4w, floor1: 3 free 4w, floor2: 0 free 4w, floor3: 3 free 4w
        parking = [
            [[4, 4]],
            [[4, 4, 4]],
            [[2, 2]],
            [[4, 4, 4]],
        ]
        sol = make_solution(parking)
        spot_id = sol.park(4, "v1", "t1", 1)
        self.assertEqual(spot_id, "1-0-0")

    def test_falls_back_to_single_floor_with_free_spots(self):
        parking = [
            [[0, 0]],
            [[2, 2]],
        ]
        sol = make_solution(parking)
        spot_id = sol.park(2, "v1", "t1", 1)
        self.assertEqual(spot_id, "1-0-0")

    def test_no_free_spots_anywhere_returns_empty(self):
        parking = [[[0, 0]], [[0, 0]]]
        sol = make_solution(parking)
        spot_id = sol.park(2, "v1", "t1", 1)
        self.assertEqual(spot_id, "")


class TestSearchVehicle(unittest.TestCase):
    def test_search_by_vehicle_number_and_ticket_id(self):
        sol = make_solution(SINGLE_FLOOR)
        spot_id = sol.park(2, "bh234", "tkt4534", 0)
        self.assertEqual(sol.search_vehicle("bh234"), spot_id)
        self.assertEqual(sol.search_vehicle("tkt4534"), spot_id)

    def test_search_unknown_query_returns_empty_string(self):
        sol = make_solution(SINGLE_FLOOR)
        self.assertEqual(sol.search_vehicle("no-such-vehicle"), "")

    def test_search_after_failed_park_not_indexed(self):
        parking = [[[2]]]
        sol = make_solution(parking)
        sol.park(2, "v1", "t1", 0)          # takes the only spot
        result = sol.park(2, "v2", "t2", 0)  # fails, spot_id == ""
        self.assertEqual(result, "")
        self.assertEqual(sol.search_vehicle("v2"), "")
        self.assertEqual(sol.search_vehicle("t2"), "")


class TestRemoveVehicle(unittest.TestCase):
    def test_remove_parked_vehicle_returns_true_and_frees_spot(self):
        sol = make_solution(SINGLE_FLOOR)
        spot_id = sol.park(2, "bh234", "tkt4534", 0)  # "0-0-2"
        self.assertEqual(sol.get_free_spots_count(0, 2), 6)
        self.assertTrue(sol.remove_vehicle(spot_id))
        self.assertEqual(sol.get_free_spots_count(0, 2), 7)

    def test_remove_vehicle_out_of_bounds_row_returns_false(self):
        sol = make_solution(SINGLE_FLOOR)
        self.assertFalse(sol.remove_vehicle("0-99-0"))

    def test_remove_vehicle_out_of_bounds_col_returns_false(self):
        sol = make_solution(SINGLE_FLOOR)
        self.assertFalse(sol.remove_vehicle("0-0-99"))

    def test_remove_vehicle_from_already_free_active_spot_returns_false(self):
        sol = make_solution(SINGLE_FLOOR)
        # "0-0-0" is an active (type 4) spot but nothing parked there yet
        self.assertFalse(sol.remove_vehicle("0-0-0"))

    @unittest.expectedFailure
    def test_remove_vehicle_on_inactive_spot_should_not_crash(self):
        # BUG: "0-1-3" is an inactive (type 0) spot -> self.parking_spots[row][col]
        # is None, and remove_vehicle() calls .is_parked() on it directly,
        # raising AttributeError instead of returning False.
        sol = make_solution(SINGLE_FLOOR)
        self.assertFalse(sol.remove_vehicle("0-1-3"))

    def test_remove_vehicle_invalid_spot_id_format_raises(self):
        # Documents current behavior: a malformed spotId (not "floor-row-col")
        # raises ValueError from int(...)/unpacking rather than returning False.
        sol = make_solution(SINGLE_FLOOR)
        with self.assertRaises(ValueError):
            sol.remove_vehicle("not-a-spot-id")

    def test_spot_reusable_after_removal(self):
        sol = make_solution(SINGLE_FLOOR)
        first = sol.park(2, "v1", "t1", 0)      # "0-0-2"
        sol.remove_vehicle(first)
        second = sol.park(2, "v2", "t2", 0)     # should reuse "0-0-2" again
        self.assertEqual(second, first)

    def test_search_still_returns_old_spot_after_removal(self):
        # documents current behavior: search index isn't cleared on remove
        sol = make_solution(SINGLE_FLOOR)
        spot_id = sol.park(2, "v1", "t1", 0)
        sol.remove_vehicle(spot_id)
        self.assertEqual(sol.search_vehicle("v1"), spot_id)


class TestEndToEndScenario(unittest.TestCase):
    def test_full_flow_from_problem_statement(self):
        sol = make_solution(SINGLE_FLOOR)

        spot_id = sol.park(2, "bh234", "tkt4534", 0)
        self.assertEqual(spot_id, "0-0-2")

        self.assertEqual(sol.search_vehicle("bh234"), "0-0-2")
        self.assertEqual(sol.search_vehicle("tkt4534"), "0-0-2")

        self.assertEqual(sol.get_free_spots_count(0, 2), 6)

        self.assertTrue(sol.remove_vehicle("0-0-2"))
        self.assertEqual(sol.get_free_spots_count(0, 2), 7)

    def test_park_fill_all_spots_then_fail(self):
        parking = [[[2, 2], [4, 0]]]
        sol = make_solution(parking)

        s1 = sol.park(2, "v1", "t1", 0)
        s2 = sol.park(2, "v2", "t2", 0)
        s3 = sol.park(4, "v3", "t3", 0)

        self.assertEqual({s1, s2, s3}, {"0-0-0", "0-0-1", "0-1-0"})
        self.assertEqual(sol.park(2, "v4", "t4", 0), "")
        self.assertEqual(sol.park(4, "v5", "t5", 0), "")

        self.assertTrue(sol.remove_vehicle(s1))
        s6 = sol.park(2, "v6", "t6", 0)
        self.assertEqual(s6, s1)


if __name__ == "__main__":
    unittest.main(verbosity=2)