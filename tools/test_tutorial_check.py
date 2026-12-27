"""Planted breaks for tools/tutorial_check.py (T-WS-034b, T-WS-034c). Run: python -m unittest discover -s tools -p "test_*.py"."""
import unittest

import tutorial_check as tc

RULES = "# CLAUDE.md\n\n## Need\n\n- a\n\n## QA\n\n- b\n\n## Spending\n"


class TemplateHeadings(unittest.TestCase):
    def test_equal_headings_pass(self):
        self.assertEqual(tc.template_problems(RULES, RULES.replace("- a", "- <a>")), [])

    def test_a_missing_section_fails_and_is_named(self):
        got = tc.template_problems(RULES, "# T\n\n## Need\n\n## Spending\n")
        self.assertEqual(got, ["templates/CLAUDE.md lacks the section 'QA' of CLAUDE.md"])

    def test_an_extra_section_fails(self):
        got = tc.template_problems(RULES, RULES + "\n## How to think\n")
        self.assertEqual(len(got), 1)
        self.assertIn("How to think", got[0])

    def test_another_order_fails(self):
        got = tc.template_problems(RULES, "# T\n\n## QA\n\n## Need\n\n## Spending\n")
        self.assertEqual(got, ["templates/CLAUDE.md holds the sections of CLAUDE.md in another order"])

    def test_a_heading_inside_a_code_fence_is_not_a_section(self):
        self.assertEqual(tc.headings("## A\n\n```\n## B\n```\n"), ["A"])

    def test_the_real_template_matches(self):
        self.assertEqual(tc.problems(), [])


class StaleRoles(unittest.TestCase):
    def test_two_sessions_fails(self):
        self.assertEqual(len(tc.stale_problems("c.md", "the two sessions forbid it")), 1)

    def test_two_kinds_of_session_fails(self):
        self.assertEqual(len(tc.stale_problems("c.md", "memory and the Two kinds of session")), 1)

    def test_other_twos_pass(self):
        self.assertEqual(tc.stale_problems("c.md", "Two kinds of requirement. Two roles held for one day."), [])


class StaleTitles(unittest.TestCase):
    def test_a_title_with_two_agents_fails(self):
        self.assertEqual(len(tc.title_problems("c.md", "# 19. From two agents to many\n\ntext\n")), 1)

    def test_a_readme_row_with_two_agents_fails_but_its_file_name_does_not(self):
        row = "| [19. From two agents to many](from-three-roles-to-many-agents.md) | x | 15 min |"
        self.assertEqual(len(tc.title_problems("README.md", row)), 1)
        ok = "| [19. From three roles to many agents](from-three-roles-to-many-agents.md) | x | 15 min |"
        self.assertEqual(tc.title_problems("README.md", ok), [])

    def test_body_text_is_not_a_title(self):
        self.assertEqual(tc.title_problems("c.md", "# T\n\n- Two agents change the same file.\n"), [])

class History(unittest.TestCase):
    """T-WS-042a: planted project history outside the case log."""

    def test_a_date_fails(self):
        self.assertEqual(len(tc.history_problems("tutorial/map.md", "It broke on 2026-12-01.")), 1)

    def test_a_money_amount_fails(self):
        self.assertEqual(len(tc.history_problems("tutorial/map.md", "It cost US$350.")), 1)

    def test_the_author_and_this_project_fail(self):
        self.assertEqual(len(tc.history_problems("tutorial/map.md", "The author said so.\nIn this project it broke.")), 2)

    def test_a_project_noun_and_a_decision_id_fail(self):
        self.assertEqual(len(tc.history_problems("tutorial/map.md", "Agent E2 holds it.\nSee D-133.")), 2)

    def test_a_table_row_may_name_a_repository(self):
        self.assertEqual(tc.history_problems("tutorial/17-x.md", "| A site | [x](y) | isvara |"), [])

    def test_a_project_id_fails(self):
        self.assertEqual(len(tc.history_problems("tutorial/map.md", "See R-WS-042 and DESIGN-7.")), 1)

    def test_the_form_of_an_id_passes(self):
        self.assertEqual(tc.history_problems("tutorial/names-and-vocabulary.md", "IDs look like GOAL-n and Q-repository-n."), [])

    def test_a_link_target_and_a_code_fence_pass(self):
        text = "See [file](../spec/author-input/x.md).\n\n```\n2026-12-01\n```\n"
        self.assertEqual(tc.history_problems("tutorial/map.md", text), [])

    def test_the_case_log_may_hold_history(self):
        self.assertEqual(tc.history_problems("tutorial/case-study.md", "On 2026-12-01 it cost US$350."), [])


class Sentences(unittest.TestCase):
    """T-WS-042b: sentence length and the tutorial phrases."""

    phrases = [__import__("re").compile(r"(?i)\bfrom end to end\b")]

    def test_a_long_sentence_fails(self):
        text = "One " + "word " * 45 + "end."
        self.assertEqual(len(tc.sentence_problems("c.md", text, [])), 2)  # too long, and the average is over the limit

    def test_short_sentences_pass(self):
        self.assertEqual(tc.sentence_problems("c.md", "A short one. Another short one.", []), [])

    def test_a_phrase_fails(self):
        self.assertEqual(len(tc.sentence_problems("c.md", "It runs from end to end.", self.phrases)), 1)

    def _root(self, text, allowed):
        import tempfile
        from pathlib import Path
        root = Path(tempfile.mkdtemp())
        (root / "tutorial").mkdir()
        (root / "tools").mkdir()
        (root / "tutorial" / "c.md").write_text(text, encoding="utf-8")
        (root / "tools" / "tutorial_long_sentences.yaml").write_text(f"c.md: {allowed}\n" if allowed else "{}\n", encoding="utf-8")
        return root

    def test_a_sentence_over_25_words_above_the_file_fails(self):
        text = "One " + "word " * 29 + "end.\n"
        self.assertEqual(len(tc.long_sentence_problems(self._root(text, 0))), 1)

    def test_a_sentence_over_25_words_in_the_file_passes(self):
        text = "One " + "word " * 29 + "end.\n"
        self.assertEqual(tc.long_sentence_problems(self._root(text, 1)), [])

    def test_a_long_table_cell_and_a_long_quote_count(self):
        long = "One " + "word " * 29 + "end."
        self.assertEqual(len(tc.long_sentence_problems(self._root(f"| a | {long} |\n|---|---|\n\n> {long}\n", 0))), 1)
        self.assertEqual(tc.long_sentence_problems(self._root(f"| a | {long} |\n|---|---|\n\n> {long}\n", 2)), [])

    def test_a_link_ends_a_piece_so_a_long_sentence_broken_by_a_link_does_not_count(self):
        text = "One " + "word " * 14 + "[a link](x.md) " + "word " * 14 + "end.\n"
        self.assertEqual(tc.long_sentence_problems(self._root(text, 0)), [])

    def test_a_count_below_the_file_fails(self):
        self.assertEqual(len(tc.long_sentence_problems(self._root("A short one.\n", 1))), 1)

    def test_tables_code_and_details_are_not_prose(self):
        text = "| " + "word " * 60 + "|\n\n```\n" + "word " * 60 + "\n```\n\n<details>\n" + "word " * 60 + "\n</details>\n"
        self.assertEqual(tc.sentence_problems("c.md", text, []), [])


class Drawings(unittest.TestCase):
    """T-WS-042c: a chapter that needs a drawing holds one."""

    def test_the_real_tutorial_has_them(self):
        self.assertEqual(tc.drawing_problems(tc.ROOT), [])

    def test_a_chapter_without_one_fails(self):
        import tempfile, pathlib
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / "tutorial").mkdir()
            (pathlib.Path(d) / "tutorial" / "map.md").write_text("# 3. Map\n\nText only.\n", encoding="utf-8")
            self.assertEqual(len(tc.drawing_problems(pathlib.Path(d))), 1)



class Abbreviations(unittest.TestCase):
    def test_an_undefined_first_use_fails(self):
        got = tc.abbreviation_problems("c.md", "Line one.\nAsk QA for a verdict.\n")
        self.assertEqual(got, ["c.md:2: uses QA before defining it on the page"])

    def test_a_definition_at_the_first_use_passes(self):
        self.assertEqual(tc.abbreviation_problems("c.md", "Ask quality assurance (QA) now. QA answers.\n"), [])

    def test_a_use_before_the_definition_fails(self):
        got = tc.abbreviation_problems("c.md", "QA first. Later quality assurance (QA).\n")
        self.assertEqual(len(got), 1)

    def test_ci_and_sdd_follow_the_same_rule(self):
        self.assertEqual(len(tc.abbreviation_problems("c.md", "It runs in CI. Stay in SDD mode.\n")), 2)
        self.assertEqual(tc.abbreviation_problems("c.md", "continuous integration (CI) runs. SDD stands for spec-driven development: use SDD.\n"), [])

    def test_a_bare_readme_fails_and_readme_md_passes(self):
        self.assertEqual(len(tc.abbreviation_problems("c.md", "Read the README first.\n")), 1)
        self.assertEqual(tc.abbreviation_problems("c.md", "Read README.md first.\n"), [])

    def test_a_code_fence_is_skipped(self):
        self.assertEqual(tc.abbreviation_problems("c.md", "```\nQA README\n```\n"), [])


class Steps(unittest.TestCase):
    """T-WS-052a and T-WS-052b: planted faults in the step file, a step page and a picture."""
    STEPS = {"before": ["a"], "steps": [{"page": "s", "chapters": ["b"]}], "more": ["README"]}
    GOOD = ("# Do one thing\n\n![p](../images/tutorial-s-steps.svg)\n\nText.\n\n## The steps\n\n1. **You: do it.** Now.\n\n> **A prompt:** Do it.\n\n"
            "## The example\n\n![p](../images/tutorial-s-example.svg)\n\n## Tips\n\n- One.\n\n## Your result\n\nA thing.\n\n## Read more\n\n- [B](b.md): more.\n")

    def page(self, text):
        return tc.step_page_problems("s.md", text, "s", ["b"])

    def test_a_good_set_passes(self):
        self.assertEqual(tc.placement_problems(self.STEPS, {"a", "b", "s", "README"}), [])
        self.assertEqual(self.page(self.GOOD), [])

    def test_a_chapter_with_no_place_a_missing_one_and_a_double_fail(self):
        self.assertIn("lacks c", tc.placement_problems(self.STEPS, {"a", "b", "c", "s", "README"})[0])
        self.assertIn("names b, which", tc.placement_problems(self.STEPS, {"a", "s", "README"})[0])
        self.assertIn("twice", tc.placement_problems({**self.STEPS, "more": ["README", "a"]}, {"a", "b", "s", "README"})[0])

    def test_a_seventh_step_fails(self):
        steps = [{"page": f"s{n}", "chapters": []} for n in range(7)]
        got = tc.placement_problems({"before": [], "steps": steps, "more": []}, {f"s{n}" for n in range(7)})
        self.assertEqual(len(got), 1)

    def test_each_fault_of_a_page_fails(self):
        for bad in (self.GOOD.replace("Text.", "word " * 281), self.GOOD.replace("## Tips\n", ""), self.GOOD.replace("![p](../images/tutorial-s-example.svg)", ""),
                    self.GOOD.replace("**You: do it.**", "**Do it.**"), self.GOOD.replace("(b.md)", "(c.md)")):
            self.assertEqual(len(self.page(bad)), 1, bad[:60])

    def test_a_numbered_title_and_a_numbered_link_fail(self):
        self.assertEqual(len(tc.number_problems("c.md", "# 3. The map\n\nSee [chapter 4](goals.md) and [5](x.md).\n")), 3)
        self.assertEqual(tc.number_problems("c.md", "# The map\n\nSee [Goals](goals.md).\n"), [])

    def test_a_colour_without_a_meaning_or_a_key_fails(self):
        box = '<rect x="1" y="1" width="200" height="60" rx="6" fill="{0}" stroke="#000"/>'
        key = '<rect x="1" y="1" width="16" height="16" rx="4" fill="{0}" stroke="#000"/>\n<text x="25" y="14">{1}</text>'
        self.assertEqual(len(tc.colour_problems("p", box.format("#efe9f8"))), 1)
        self.assertEqual(len(tc.colour_problems("p", box.format("#dbe8fb"))), 1)
        self.assertEqual(len(tc.colour_problems("p", box.format("#dbe8fb") + key.format("#dbe8fb", "Person"))), 1)
        self.assertEqual(tc.colour_problems("p", box.format("#dbe8fb") + key.format("#dbe8fb", "You") + box.format("#ebedf0")), [])



if __name__ == "__main__":
    unittest.main()


class TaughtTerms(unittest.TestCase):
    def test_a_term_in_bold_passes(self):
        self.assertEqual(tc.taught_problems("c.md", "- **A linter** reads code.", ["linter"]), [])

    def test_a_term_in_a_heading_passes(self):
        self.assertEqual(tc.taught_problems("c.md", "## Branch, pull request and merge\n", ["pull request"]), [])

    def test_a_missing_term_fails_and_is_named(self):
        got = tc.taught_problems("c.md", "A linter is mentioned but not taught.", ["linter"])
        self.assertEqual(got, ["c.md: does not teach 'linter' (R-WS-044)"])

    def test_the_real_chapters_teach_every_term(self):
        self.assertEqual([p for p in tc.problems() if "R-WS-044" in p], [])


class MethodSync(unittest.TestCase):
    """Planted breaks for the tutorial's step with the method (T-WS-047a, T-WS-047b)."""
    SRC = {"rule 1": "1. Do a. Checked by: x.", "method/a.md": "# A\n\n- b\n"}
    CH = {"13.md": "Reads the default branch. Section Facts."}

    def mapping(self):
        return {"rules": {1: {"sha": tc.text_hash(self.SRC["rule 1"]), "taught": [["13.md", "reads the default branch"]]}},
                "method": {"a.md": {"sha": tc.text_hash(self.SRC["method/a.md"]), "skip": "project only"}}}

    def test_a_matching_map_passes(self):
        self.assertEqual(tc.sync_problems(self.SRC, self.mapping(), self.CH), [])

    def test_a_changed_rule_fails_and_prints_the_new_hash(self):
        src = dict(self.SRC, **{"rule 1": "1. Do a and b. Checked by: x."})
        got = tc.sync_problems(src, self.mapping(), self.CH)
        self.assertEqual(len(got), 1)
        self.assertIn(tc.text_hash(src["rule 1"]), got[0])

    def test_white_space_alone_does_not_change_the_hash(self):
        src = dict(self.SRC, **{"method/a.md": "# A\n\n\n-   b\n"})
        self.assertEqual(tc.sync_problems(src, self.mapping(), self.CH), [])

    def test_a_new_rule_or_file_with_no_entry_fails(self):
        src = dict(self.SRC, **{"rule 2": "2. New. Checked by: y.", "method/new.md": "# N"})
        got = tc.sync_problems(src, self.mapping(), self.CH)
        self.assertEqual(len(got), 2)
        self.assertTrue(all("has no entry" in g for g in got))

    def test_a_missing_phrase_fails(self):
        self.assertEqual(len(tc.sync_problems(self.SRC, self.mapping(), {"13.md": "nothing here"})), 1)

    def test_an_entry_with_no_chapter_and_no_skip_fails(self):
        m = self.mapping()
        m["rules"][1]["taught"] = []
        self.assertEqual(len(tc.sync_problems(self.SRC, m, self.CH)), 1)

    def test_an_entry_for_a_removed_source_fails(self):
        src = {"rule 1": self.SRC["rule 1"]}
        got = tc.sync_problems(src, self.mapping(), self.CH)
        self.assertEqual(len(got), 1)
        self.assertIn("method/a.md", got[0])


class Taglines(unittest.TestCase):
    """Planted breaks for the tagline rule at the source (T-WS-048a)."""

    def test_the_heading_the_site_refused_fails(self):
        got = tc.tagline_problems("c.md", "## Day fifteen: one page, seven rulings\n")
        self.assertEqual(len(got), 1)

    def test_a_counted_pair_in_a_list_line_fails(self):
        self.assertEqual(len(tc.tagline_problems("c.md", "- Many questions, one answer\n")), 1)

    def test_a_verb_pair_and_an_arrow_chain_fail(self):
        self.assertEqual(len(tc.tagline_problems("c.md", "Measure & operate\n\nCreate → Build → Challenge\n")), 2)

    def test_a_full_sentence_passes(self):
        self.assertEqual(tc.tagline_problems("c.md", "One page holds the rulings that edit the same files, and they merge in turn.\n"), [])

    def test_code_and_tables_are_not_read(self):
        self.assertEqual(tc.tagline_problems("c.md", "```\nOne book. Three paths.\n```\n\n| One book. Three paths. |\n"), [])

    def test_a_short_line_with_no_counted_group_passes(self):
        self.assertEqual(tc.tagline_problems("c.md", "## Merge the first pull request\n\nRun every check.\n"), [])

    def test_the_word_limit_is_nine_words(self):
        nine = "One book holds many parts, one site reads them"          # 9 words
        ten = "One book holds many parts, one site reads them today"      # 10 words
        self.assertEqual(len(nine.split()), 9)
        self.assertEqual(len(tc.tagline_problems("c.md", nine)), 1)
        self.assertEqual(tc.tagline_problems("c.md", ten), [])

    def test_a_long_arrow_chain_fails(self):
        self.assertEqual(len(tc.tagline_problems("c.md", "Plan → Build → Test → Check → Merge → Review\n")), 1)

    def test_the_templates_and_the_readme_are_read(self):
        import tempfile, pathlib
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "tutorial" / "templates").mkdir(parents=True)
            (root / "tutorial" / "templates" / "X.md").write_text("Many questions, one answer\n")
            got = [p for p in tc.template_tagline_problems(root)]
        self.assertEqual(len(got), 1)
