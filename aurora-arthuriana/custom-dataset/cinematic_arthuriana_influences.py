import graphviz

dot = graphviz.Digraph('cinematic_arthuriana_influences', comment="Influences on Cinematic Athuriana")
dot.attr(compound='true')

'''
Key

media formats:
 - Film = green
 - Medieval Text = red
 - Book = blue
 - Stage Production = yellow
 - Other = orange

relationship types:
 - Adaptation = purple
 - Inspiration = cyan
 - Continuation (i.e. same series) = black

'''

# Nodes
## template: dot.node("", color='')
    # Valiant
dot.node("Prince Valiant (1954)", color='green')
dot.node("Prince Valiant (1997)", color='green')
dot.node("Hal Foster's Prince Valiant", color='orange')

    # Perceval/Parsival/Parzival/Percival/etc.
dot.node("Parsifal (1904)", color='green')
dot.node("The Evil Forest", color='green')
dot.node("Parsifal (1982)", color='green')
dot.node("Richard Wagner's Parsifal", color='yellow')
dot.node("Parzival by Wolfram von Eschenbach", color='red')
dot.node("Perceval, the Story of the Grail by Chrétien de Troyes", color='red')
dot.node("Parzival (1979)", color='green')
dot.node("To Parsifal", color='green')
dot.node("Percevel le gallois", color='green')
dot.node("Parsifal (1912)", color='green')

    # T.H. White
dot.node("Disney's The Sword in the Stone", color='green')
dot.node("Camelot (1967)", color='green')
dot.node("Camelot (musical)", color='yellow')
dot.node("The Sword in the Stone", color='blue')
dot.node("The Queen of Air and Darkness", color='blue')
dot.node("The Ill-Made Knight", color='blue')
dot.node("The Candle in the Wind", color='blue')
dot.node("The Book of Merlyn", color='blue')
dot.node("Le Morte D'Arthur", color='red')

    # Twain
dot.node("A Connecticut Yankee in King Arthur's Court by Mark Twain", color='blue')
dot.node("A Connecticut Yankee in King Arthur's Court 1920", color='green')
dot.node("A Connecticut Yankee musical", color='yellow')
dot.node("A Connecticut Yankee musical revival", color='yellow')
dot.node("A Connecticut Yankee 1931", color='green')
dot.node("A Connecticut Yankee in King Arthur's Court 1949", color='green')
dot.node("A Connecticut Yankee 1955", color='green')
dot.node("A Connecticut Yankee in King Arthur's Court 1970", color='green')
dot.node("Unidentified Flying Oddball", color='green')
dot.node("The New Adventures of a Connecticut Yankee in King Arthur's Court", color='green')
dot.node("A Connecticut Yankee in King Arthur's Court 1989", color='green')
dot.node("A Kid in King Arthur's Court", color='green')
dot.node("A Young Connecticut Yankee in King Arthur's Court", color='green')
dot.node("A Knight in Camelot", color='green')


# Edges
## template: dot.edge("", "", color='')
dot.edge("Hal Foster's Prince Valiant", "Prince Valiant (1954)", color='purple')
dot.edge("Hal Foster's Prince Valiant", "Prince Valiant (1997)", color='purple')

dot.edge("Perceval, the Story of the Grail by Chrétien de Troyes", "Prince Valiant (1954)", color='cyan')

dot.edge("Richard Wagner's Parsifal", "Parsifal (1904)", color='purple')
dot.edge("Richard Wagner's Parsifal", "Parsifal (1912)", color='purple')
dot.edge("Richard Wagner's Parsifal", "The Evil Forest", color='purple')
dot.edge("Richard Wagner's Parsifal", "Parsifal (1982)", color='purple')
dot.edge("Parzival by Wolfram von Eschenbach", "Richard Wagner's Parsifal", color='cyan')
dot.edge("Perceval, the Story of the Grail by Chrétien de Troyes", "Richard Wagner's Parsifal", color='cyan')
dot.edge("Parzival by Wolfram von Eschenbach", "Parzival (1979)", color='purple')
dot.edge("Richard Wagner's Parsifal", "To Parsifal", color='cyan')
dot.edge("Perceval, the Story of the Grail by Chrétien de Troyes", "Percevel le gallois", color='purple')

    # Once and Future King subgraph
with dot.subgraph(name='cluster The Once and Future King by T.H. White') as c:
    c.attr(color='blue')
    c.edge("The Sword in the Stone", "The Queen of Air and Darkness")
    c.edge("The Queen of Air and Darkness", "The Ill-Made Knight")
    c.edge("The Ill-Made Knight", "The Candle in the Wind")
    c.edge("The Candle in the Wind", "The Book of Merlyn")
    c.attr(label='The Once and Future King by T.H. White')

dot.edge("The Sword in the Stone", "Disney's The Sword in the Stone", color='purple')
dot.edge("Camelot (musical)", "Camelot (1967)", color='purple')
dot.edge("The Ill-Made Knight", "Camelot (musical)", color='purple')
dot.edge("The Candle in the Wind", "Camelot (musical)", color='purple')
dot.edge("Le Morte D'Arthur", "The Sword in the Stone", lhead="cluster The Once and Future King by T.H. White", color='purple')

dot.edge("A Connecticut Yankee in King Arthur's Court by Mark Twain", "A Connecticut Yankee in King Arthur's Court 1920", color='purple')
dot.edge("A Connecticut Yankee in King Arthur's Court 1920", "A Connecticut Yankee musical", color='purple')
dot.edge("A Connecticut Yankee musical", "A Connecticut Yankee musical revival", color='purple')
dot.edge("A Connecticut Yankee in King Arthur's Court 1920", "A Connecticut Yankee 1931", color='purple')
dot.edge("A Connecticut Yankee in King Arthur's Court by Mark Twain", "A Connecticut Yankee in King Arthur's Court 1949", color='purple')
dot.edge("A Connecticut Yankee in King Arthur's Court by Mark Twain", "A Connecticut Yankee 1955", color='purple')
dot.edge("A Connecticut Yankee musical revival", "A Connecticut Yankee 1955", color='cyan')
dot.edge("A Connecticut Yankee in King Arthur's Court by Mark Twain", "A Connecticut Yankee in King Arthur's Court 1970", color='purple')
dot.edge("A Connecticut Yankee in King Arthur's Court by Mark Twain", "Unidentified Flying Oddball", color='cyan')
dot.edge("A Connecticut Yankee in King Arthur's Court by Mark Twain", "The New Adventures of a Connecticut Yankee in King Arthur's Court", color='cyan')
dot.edge("A Connecticut Yankee in King Arthur's Court by Mark Twain", "A Connecticut Yankee in King Arthur's Court 1989", color='cyan')
dot.edge("A Connecticut Yankee in King Arthur's Court by Mark Twain", "A Kid in King Arthur's Court", color='cyan')
dot.edge("A Connecticut Yankee in King Arthur's Court by Mark Twain", "A Young Connecticut Yankee in King Arthur's Court", color='cyan')
dot.edge("A Connecticut Yankee in King Arthur's Court by Mark Twain", "A Knight in Camelot", color='cyan')

# Render
dot.render(view=True)