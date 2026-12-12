import unittest

from patch.apply_patch_v331 import patch_mealplan_layout


class MealPlanLayoutTests(unittest.TestCase):
    v331_import = 'import type { PlanEntryType } from "~/lib/api/types/meal-plan";'
    v332_import = 'import { getScaledRecipes } from "~/composables/use-group-mealplan";'
    leftover_import = 'import { isMealplanLeftover } from "~/composables/use-mealplan-leftovers";'
    shopping = "    recipes: getScaledRecipes(day.meals),"

    def test_v332_preserves_order_and_filters_only_shopping_recipes(self):
        source = f"""{self.v332_import}
const sections: DaySection[] = [];
for (const meal of day.meals) {{
  const last = sections.at(-1);
  if (last && last.meals[0].entryType === meal.entryType) {{
    last.meals.push(meal);
  }}
}}
return {{
    sections,
{self.shopping}
}};
"""
        expected = source.replace(
            self.v332_import, self.v332_import + "\n" + self.leftover_import,
        ).replace(
            self.shopping,
            "    recipes: getScaledRecipes(day.meals.filter(meal => !isMealplanLeftover(meal))),",
        )
        self.assertEqual(patch_mealplan_layout(source), expected)
        self.assertEqual(patch_mealplan_layout(expected), expected)

    def test_v331_import_still_supported(self):
        result = patch_mealplan_layout(f"{self.v331_import}\n{self.shopping}\n")
        self.assertIn(self.v331_import + "\n" + self.leftover_import, result)
        self.assertEqual(patch_mealplan_layout(result), result)

    def test_unrecognized_or_ambiguous_import_fails_closed(self):
        for imports in ("", self.v331_import + "\n" + self.v332_import):
            with self.subTest(imports=imports), self.assertRaisesRegex(RuntimeError, "layout leftover import"):
                patch_mealplan_layout(f"{imports}\n{self.shopping}\n")

    def test_unknown_shopping_input_fails_closed(self):
        with self.assertRaisesRegex(RuntimeError, "layout day shopping filter"):
            patch_mealplan_layout(self.v332_import)
