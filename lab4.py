class products:
    def __init__(self, name: str, description: str, cost: int, tags=None):   
        self.name = self.formatName(name)
        self.description = description
        self.cost = cost
        if (tags is None):
            tags = list()
        if (self.validate_tags(tags)):
            self.tags = tags
    
    def __setattr__(self, name, value):
        print("сработал __setattr__")
        self.__dict__[name] = value

    def __getitem__(self,index):
        print("сработал __getitem__")
        return self.tags[index]

    def addTag(self,tag):
        self.tags.append(tag)

    def showTags(self):
        print(self.tags)

    def __iter__(self):
        return iter(self.tags)  

    def __repr__(self):
        return (f"products(name={self.name!r}, description={self.description!r}, "
                f"cost={self.cost!r}, tags={self.tags!r})")

    def filter_tags_by_substring(self, substring: str):
        for tag in self.tags:
            if substring in tag:
                yield tag

    @staticmethod
    def validate_tags(tags):
        if not isinstance(tags, list):
            return False
        seen = set()
        for tag in tags:
            if not isinstance(tag, str) or tag == "":
                return False
            if tag in seen:
                return False
            seen.add(tag)
        return True
    
    @staticmethod
    def formatName(name):
        iterator = iter(name)
        result = []
        upper_flag = True
        for ch in iterator:
            if upper_flag:
                result.append(ch.upper())
            else:
                result.append(ch.lower())
            upper_flag = not upper_flag
        return ''.join(result)  


class car(products):
    def __init__(self, name: str, description: str, cost: int, tags: list, motor: str, color: str):
        super().__init__(name, description, cost, tags)
        self.motor = motor
        self.color = color


baobab = products("baobab","ne braga", 199)
baobab.addTag("zolo")
baobab.addTag("yolo")
baobab.addTag("nety menya")
baobab.showTags()
print(baobab[0])
print(baobab.name)
print(repr(baobab))
generator = baobab.filter_tags_by_substring("olo")
while True:
    try:
        print(next(generator))
    except StopIteration:
        print("нет тэгов!")
        break