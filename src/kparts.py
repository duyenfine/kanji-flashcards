# Meaning of each kanji inside the example words. D: usual meaning in a word. W: words that need their own breakdown.
D = dict(x.split(':') for x in '''日:day|一:one|国:country|人:person|年:year|大:big|十:ten|二:two|本:origin|中:middle|長:chief|出:go out|三:three|時:time|行:go|見:see|月:month|分:part|後:after|前:before|生:life|五:five|間:interval|上:up|東:east|四:four|今:now|金:money|九:nine|入:enter|学:study|高:high|円:yen|子:child|外:outside|八:eight|六:six|下:under|来:come|気:spirit|小:small|七:seven|山:mountain|話:talk|女:woman|北:north|午:noon|百:hundred|書:book|先:ahead|名:name|川:river|千:thousand|水:water|半:half|男:man|西:west|電:electricity|校:school|語:language|土:earth|木:tree|聞:hear|食:eat|車:vehicle|何:what|南:south|万:ten thousand|毎:every|白:white|天:sky|母:mother|火:fire|右:right|読:read|友:friend|左:left|休:rest|父:father|雨:rain|社:company|口:opening|計:measure|銀:silver|旅:travel|花:flower|自:self|手:hand|京:capital|地:ground|鉄:iron|週:week|元:origin|鳥:bird|彼:he|正:exact|辞:words|図:drawing|館:hall|有:have|泳:swim|関:barrier|英:England|物:thing|葉:leaf|新:new|堂:hall|転:turn|筆:brush|朝:morning|面:face|方:way|夏:summer|祖:ancestor|戸:door'''.split('|'))
YOBI = '曜日:day of the week'
W = dict(x.split('=') for x in f'''日本=日:sun|本:origin
日本人=日本:Japan|人:person
日本語=日本:Japan|語:language
日曜日=日:sun|{YOBI}
月曜日=月:moon|{YOBI}
火曜日=火:fire|{YOBI}
水曜日=水:water|{YOBI}
木曜日=木:tree|{YOBI}
金曜日=金:gold|{YOBI}
土曜日=土:earth|{YOBI}
外国人=外国:foreign country|人:person
一日中=一日:one day|中:all through
一本=一:one|本:counter for long, thin things
小学校=小:small|学校:school
三時半=三時:three o’clock|半:half
富士山=富士:Fuji|山:mountain
万年筆=万年:ten thousand years|筆:brush
一時=一:one|時:hour
九時=九:nine|時:hour
何時=何:what|時:hour
五分=五:five|分:minute
銀行=銀:silver|行:business house
名前=名:name|前:front
先生=先:earlier|生:born
学生=学:study|生:pupil
人間=人:person|間:between
上手=上:upper|手:hand
長男=長:eldest|男:male
女の人=女:female|人:person
男の人=男:male|人:person
女の子=女:female|子:child
男の子=男:male|子:child
先週=先:last|週:week
来年=来:coming|年:year
来週=来:coming|週:week
今年=今:this|年:year
今月=今:this|月:month
今日=今:this|日:day
天気=天:sky|気:air
天国=天:heaven|国:country
物語=物:thing|語:tell
南米=南:south|米:America (short form)
親友=親:close|友:friend'''.split('\n'))
isk = lambda c: '\u3400' <= c <= '\u9fff'
def parts(word):
    """[[chunk, meaning], ...] for a word with two or more kanji, else None"""
    ks = [c for c in word if isk(c)]
    if len(ks) < 2: return None
    if word in W:
        out = [p.split(':') for p in W[word].split('|')]
        assert ''.join(p[0] for p in out) == ''.join(ks), word
    else: out = [[c, D[c]] for c in ks]
    assert len(out) > 1, word
    return out
