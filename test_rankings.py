"""Check generated scores, tie handling, data joins and rank sensitivity.

Run python build.py first, then python -m unittest test_rankings.
"""
import csv
import unittest
from fractions import Fraction
from rankings import ROOT, atlas_records, get, ranks, score


def read_csv(name):
    with (ROOT / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


class RankingTests(unittest.TestCase):
    def test_scale(self):
        self.assertEqual(score([1, 1], [1, 3]), 0)
        self.assertEqual(score([5, 5], [1, 3]), 100)
        self.assertEqual(score([1, 5], [1, 3]), 75)
        self.assertEqual(score([1, 5], [2, 6]), 75)
        self.assertEqual(score([1, 5], [0, 1]), 100)
        self.assertEqual(ranks([5, 3, 5, 1, 3]), [1, 3, 1, 5, 3])
        for w in [[0, 0], [-1, 2], [1]]:
            with self.assertRaises(ValueError):
                score([1, 5], w)

    def test_tables(self):
        cfg = get('criteria')
        keys = [c['key'] for c in cfg['criteria']]
        self.assertEqual(len(set(keys)), 9)
        self.assertEqual(len({p['key'] for p in cfg['profiles']}), 4)
        grades = {r['id']: r for r in read_csv('assessments.csv')}
        self.assertEqual(len(grades), 70)
        for name, data in [('rankings.csv', atlas_records()),
                           ('hypothesis-rankings.csv', get('lead') + get('ideas'))]:
            rows = read_csv(name)
            expected = {a.get('id', f'{i:02}'): a for i, a in enumerate(data, 1)}
            self.assertEqual(len(rows), len(expected))
            self.assertEqual(set(r['id'] for r in rows), set(expected))
            for r in rows:
                a = grades[r['id']]
                self.assertEqual(r['source'], expected[r['id']]['url'])
                self.assertEqual(r['name'], expected[r['id']]['name'])
                for key in keys + ['role', 'reason']:
                    self.assertEqual(r[key], a[key])
                for key in keys:
                    self.assertIn(int(r[key]), range(1, 6))
                    ordered = sorted((int(x[key]) for x in rows), reverse=True)
                    self.assertEqual(ordered.index(int(r[key])) + 1, int(r[key+'_rank']))

            # Independently calculate via a weighted mean of grades on the 1–5 scale.
            def check(weights, prefix=None):
                numbers = [25 * (Fraction(sum(int(r[k])*w for k, w in zip(keys, weights)),
                                          sum(weights)) - 1) for r in rows]
                order = sorted(numbers, reverse=True)
                result = [order.index(v) + 1 for v in numbers]
                if prefix:
                    for r, val, place in zip(rows, numbers, result):
                        self.assertEqual(Fraction(r[prefix+'_score']), val)
                        self.assertEqual(int(r[prefix+'_rank']), place)
                return result

            for p in cfg['profiles']:
                self.assertEqual(sum(p['weights']), 100)
                check(p['weights'], p['key'])
            w = cfg['profiles'][0]['weights']
            trials = [check(w[:i]+[0]+w[i+1:]) for i in range(len(keys))]
            for r, outcomes in zip(rows, zip(*trials)):
                self.assertEqual(int(r['omit_one_best']), min(outcomes))
                self.assertEqual(int(r['omit_one_worst']), max(outcomes))


if __name__ == '__main__':
    unittest.main()
