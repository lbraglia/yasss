# from dataclasses import dataclass, field


# @dataclass
# class Procedure:
#     title: str = ""
#     tags: str = field(default_factory=list)

#     def matches(self, query):
#         return query in (self.title + " " + " ".join(self.tags))

#     def __str__(self):
#         return f"Procedure({self.title}, {self.tags!r})"


# class ProceduresList:
#     def __init__(self):
#         self._procedures = []

#     def add(self, procedure: Procedure):
#         self._procedures.append(procedure)

#     def search(self, query):
#         return [procedure for procedure in self._procedures if procedure.matches(query)]


# ztest = Procedure("Z test", ["mean", "one sample"])
# ttest = Procedure("T-test", ["mean", "two sample"])
# proptest = Procedure("Z-test", ["proportion", "two sample"])

# proclist = ProceduresList()
# for p in (ztest, ttest, proptest):
#     proclist.add(p)

# proclist.search("mean")


from dataclasses import dataclass, field


@dataclass
class Procedure:
    title: str = ""
    tags: list[str] = field(default_factory=list)

    def has_any_tag(self, query_tags: set[str]) -> bool:
        own_tags = {tag.casefold() for tag in self.tags}
        return bool(own_tags & query_tags)

    def has_all_tags(self, query_tags: set[str]) -> bool:
        own_tags = {tag.casefold() for tag in self.tags}
        return query_tags <= own_tags

    def __str__(self):
        return f"Procedure({self.title}, {self.tags!r})"


class ProceduresList:
    def __init__(self):
        self._procedures: list[Procedure] = []

    def add(self, procedure: Procedure) -> None:
        self._procedures.append(procedure)

    def filter_by_tags(self, *tags: str, match: str = "any") -> list[Procedure]:
        query_tags = {tag.strip().casefold() for tag in tags if tag.strip()}

        if not query_tags:
            return []

        if match == "any":
            return [p for p in self._procedures if p.has_any_tag(query_tags)]
        if match == "all":
            return [p for p in self._procedures if p.has_all_tags(query_tags)]

        raise ValueError("match must be 'any' or 'all'")


ztest = Procedure("Z test", ["mean", "one sample"])
ttest = Procedure("T-test", ["mean", "two sample"])
proptest = Procedure("Z-test", ["proportion", "two sample"])

proclist = ProceduresList()
for p in (ztest, ttest, proptest):
    proclist.add(p)

proclist.filter_by_tags("mean")  # procedures tagged "mean"
proclist.filter_by_tags("mean", "two sample")  # either tag
proclist.filter_by_tags("mean", "two sample", match="all")  # both tags
