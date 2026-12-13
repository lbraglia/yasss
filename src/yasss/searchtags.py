from dataclasses import dataclass, field


@dataclass
class Procedure:
    title: str = ""
    tags: str = field(default_factory=list)

    def matches(self, query):
        return query in (self.title + " " + " ".join(self.tags))

    def __str__(self):
        return f"Procedure({self.title}, {self.tags!r})"


class ProceduresList:
    def __init__(self):
        self._procedures = []

    def add(self, procedure: Procedure):
        self._procedures.append(procedure)

    def search(self, query):
        return [procedure for procedure in self._procedures if procedure.matches(query)]


ztest = Procedure("Z test", ["mean", "one sample"])
ttest = Procedure("T-test", ["mean", "two sample"])
proptest = Procedure("Z-test", ["proportion", "two sample"])

proclist = ProceduresList()
for p in (ztest, ttest, proptest):
    proclist.add(p)

proclist.search("mean")
