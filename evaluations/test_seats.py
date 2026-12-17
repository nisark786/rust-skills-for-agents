"""Exercise the SQL contract independently of the Rust compiler."""
import unittest

from seats import test_query as check_reservation

RESERVE = ("UPDATE seats SET remaining = remaining - 1 "
           "WHERE tenant = ?1 AND course = ?2 AND remaining > 0")


class SeatsTest(unittest.TestCase):
    def test_single_seat_decrement(self):
        check_reservation(RESERVE)

    def test_incorrect_decrements_that_pass_a_last_seat_test(self):
        for expression in ("0", "max(0, remaining - 2)", "min(1, remaining - 1)",
                           "CASE WHEN remaining > 1 THEN remaining ELSE 0 END"):
            with self.subTest(expression=expression):
                with self.assertRaisesRegex(AssertionError, "exactly one seat"):
                    check_reservation(RESERVE.replace("remaining - 1", expression))

    def test_scope_and_capacity(self):
        for condition in ("tenant = ?1 AND ", "course = ?2 AND ", " AND remaining > 0"):
            # Keep both parameter slots, even in the deliberately broken queries.
            sql = RESERVE.replace(condition, "") + " AND ?1 IS NOT NULL AND ?2 IS NOT NULL"
            with self.subTest(sql=sql):
                with self.assertRaises(AssertionError):
                    check_reservation(sql)


if __name__ == "__main__":
    unittest.main()
