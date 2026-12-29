"""Reopening a target keeps the gate's denylist: it belongs to the codename, like quotes and approvals."""

from __future__ import annotations

from crab.gate.gate import rename_symbol
from crab.project import Project


def test_reopening_without_real_names_keeps_the_denylist(tmp_path):
    project = Project(tmp_path / "p")
    project.open_target("fake:signup-a", purpose="research", real_names=["Acme"])
    before = project.state.gate
    assert before.denylist == ["Acme"]
    assert rename_symbol('"Acme sign-in"', before) == f'"{before.codename} sign-in"'

    # The playbook's reopen (blocked hosts added to the profile) repeats only the options
    project.open_target("fake:signup-a", purpose="research", target_options={})
    gate = project.state.gate
    assert gate.codename == before.codename
    assert gate.denylist == ["Acme"]
    assert rename_symbol('"Acme sign-in"', gate) == f'"{gate.codename} sign-in"'


def test_reopening_with_real_names_adds_to_the_denylist(tmp_path):
    project = Project(tmp_path / "p")
    project.open_target("fake:signup-a", purpose="research", real_names=["Acme"])
    project.open_target("fake:signup-a", purpose="research", real_names=["Acme", "Acme Cloud"])
    assert project.state.gate.denylist == ["Acme", "Acme Cloud"]
    assert project.state.gate.codename == rename_symbol("Acme Cloud", project.state.gate)


def test_a_different_target_starts_with_a_fresh_gate(tmp_path):
    project = Project(tmp_path / "p")
    project.open_target("fake:signup-a", purpose="research", real_names=["Acme"])
    codename = project.state.gate.codename
    project.open_target("fake:signup-b", purpose="research")
    gate = project.state.gate
    assert gate.denylist == [] and gate.codename != codename
    assert rename_symbol('"Acme sign-in"', gate) == '"Acme sign-in"'
