# Words the voice says wrong when left alone. Each rule: (words in the sentence, sound it was given, sound it should be).
# Two kinds: words with two pronunciations, picked by the sentence they are in, and words it simply gets wrong.
import re
S='([ˈˌ]?)'
def w(words,bad,good,ctx=None): return (re.compile(ctx or r"(?i)\b"+words), re.compile(bad.replace('~',S)), good.replace('~',r'\1'))
RULES=[
 # content = happy
 w('content','k~ɑːntɛnt(?!s)','kəntˈɛnt',r"heart’s content|happy and content|I am content"),
 # bow = bend down (not a bow of ribbon)
 w('bow','b~oʊ(?![a-zɹɚ])','b~aʊ',r"low bow|making a bow|another bow|made a bow|bow low|him bow and|Bow Wow"),
 w('sow','s~oʊ(?![a-zɹɚ])','s~aʊ',r"old Sow"), w('sow-thistle','s~oʊθ','s~aʊθ'),
 w('live','l~aɪv(?!z)','l~ɪv',r"Does Dorothy live|does Dorothy live|the Winkies live|rather live there|and live with Aunt|beasts that live"),
 w('lives','l~aɪvz','l~ɪvz',r"Uncle Daffy lives|the Witch lives|Uncle Butter lives"),
 w('lead','l~iːd','l~ɛd',r"lead kni"),
 w('read','ɹ~iːd(?!i)','ɹ~ɛd',r"mother read it|so she read the|Duchess read the|and she read Ribby|considered and read"),
 w('close','kl~oʊs(?![ɚt])','kl~oʊz',r"close the shop|partly close up"),
 w('use','j~uːs(?!t)','j~uːz',r"Jeremy use|use my mind|Dorothy use to|she use this|use my charm"),
 w('excuse','ɛkskj~uːs','ɛkskj~uːz',r"must excuse"),
 w('used','j~uːzd','j~uːst',r"\bused to(?! deceive| help the p| find out how heavy| hold toothpaste)|once I was used|got used|been used to|was used to it"),
 w('wound','w~uːnd','w~aʊnd',r"that wound back|and wound many"),
 w('house','h~aʊz(?!ᵻ)','h~aʊs',r'house to house|old houses in Gl'), w('permit','pˈɜːmɪt','pɚmˈɪt',r"Permit me"), w('suspect','sˈʌspɛkt','səspˈɛkt',r"almost suspect"),
 w('Should','ʃˌʊd ˈaɪ\\?','ʃˈʊd ˈaɪ.',r"^“?Should I\?"),
 w('Uff','ˈʌf m','ˈʌf, m',r'Uff Mamma'),
 w('Where are you',r'w[ˈˌ]?ɛɹ [ˈˌ]?ɑːɹ juː','wɛɹ ˈɑːɹ juː',r'Where are you\?'), w('look quick','pˈʌdəl, lˈʊk','pˈʌdəl! lˈʊk',r'Puddle, look quick'),
 # words it gets wrong
 w('scissors','s~ɪsɚz','s~ɪzɚz'), w('raspberr','ɹ~æsb','ɹ~æzb'), w('trousers','tɹ~aʊsɚz','tɹ~aʊzɚz'), w('Rosie','ɹ~oʊsi','ɹ~oʊzi'),
 w('gingham','dʒ~ɪŋæm','ɡ~ɪŋəm'), w('neckties','n~ɛktiz','n~ɛktˌaɪz'), w('piebald','p~iːb','p~aɪb'), w('beeswax','b~iːsw','b~iːzw'),
 w('ladled','l~ædəld','l~eɪdəld'), w('pate','p~æteɪ','p~eɪt'), w('stickleback','st~ɪklɪb','st~ɪkəlb'), w('lutestring','l~uːɾɛstɹɪŋ','l~uːtstɹˌɪŋ'),
 w('chenille','tʃˈɛnɪl','ʃənˈiːl'), w('Ptolemy','t~oʊlmi','t~ɑːləmi'), w('Isaac','~aɪsək','~aɪzək'), w('shepherdesses','ʃ~ɛfɚd','ʃ~ɛpɚd'),
 w('worsted','w~ɜːstᵻd','w~ʊstᵻd'), w('muslin','m~ʌsl','m~ʌzl'), w('farthing','f~ɑːɹθ','f~ɑːɹð'), w('tabor','t~æbɚ','t~eɪbɚ'),
 w('obese','oʊb~iːz','oʊb~iːs'), w('profusely','fj~uːzli','fj~uːsli'), w('ribald','ɹ~ɪbɔːld','ɹ~ɪbəld'), w('Cham','tʃˈæm','kˈæm',r"freed the Cham"),
 w('Nizam','nˈɪzæm','nɪzˈɑːm'), w('damask','d~æmæsk','d~æməsk'), w('brigands','ɡændz','ɡəndz'), w('pollard','p~ɑːlɑːɹd','p~ɑːlɚd'),
 w('boggart','b~ɑːɡɑːɹt','b~ɑːɡɚt'), w('penn’orth','p~ɛnɔːɹθ','p~ɛnɚθ'), w('owd','~oʊd','~aʊd',r"owd fossil"),
 w('half-?penny','h~æfp~ɛni',r'h\1eɪpəni'), w('roly','ɹˈoʊlipˈɑːli','ɹˌoʊlipˈoʊli'), w('poly','pˈɑːli','pˈoʊli',r"roly, poly"),
 w('Longears','l~ɔndʒɪɹz','l~ɔŋɪɹz'), w('Tabitha','tæbˈɪθ','tˈæbɪθ'), w('Thomasina','tˈɑːmɐsˌɪnə','tˌɑːməsˈiːnə'),
 w('shone','ʃ~ɑːn(?![a-z])','ʃ~oʊn'), w('entertainèd','ɛntɚtˈeɪnd','ɛntɚtˈeɪnɛd'), w('a-ploughing','ˈeɪpl','ɐpl'),
 w('Miaw','m~aɪəw','mi~aʊ'), w('Ow!','~oʊ!','~aʊ!'), w('Zow','z~oʊ','z~aʊ'), w('please’m','pl~iːzɛm','pl~iːzəm'),
 w('Tol-de-ri','tˈɑːldɚɹˈaɪdiːˈoʊ','tˌɑːl də ɹˈaɪ də ˈoʊ'),
 w('genteel','dʒˈɛntiːl','dʒɛntˈiːl'), w('sateen','sˈætiːn','sætˈiːn'), w('distribute','dˈɪstɹɪbjˌuːt','dɪstɹˈɪbjuːt'),
 w('kangaroo','kˈæŋɡɐɹˌuː','kˌæŋɡɚɹˈuː'), w('galoshes|goloshes','ɡˈælɑːʃ','ɡəlˈɑːʃ'), w('forlorn','fˈɔːɹlɔːɹn','fɔːɹlˈɔːɹn'),
 # Winnie-the-Pooh
 w('read','ɹ~iːd(?!i)','ɹ~ɛd',r"Christopher Robin read (that|the)|the-Pooh read the|what Rabbit read|Rabbit read this"), w('lives','l~aɪvz','l~ɪvz',r"whoever lives"),
 w('excuse','ɛkskj~uːs','ɛkskj~uːz',r"[Ee]xcuse me"), w('use','j~uːs(?!t)','j~uːz',r"Use (his front|what)|does Pooh use for"),
 w('hooray','hˈɔːɹeɪ','hɚɹˈeɪ'), w('growly','ɡɹˈoʊ','ɡɹˈaʊ'), w('iddle','ˈaɪdəl','ˈɪdəl',r"(?i)-iddle"), w('tra','tɹˈɑːlˌælˌæ','tɹˌɑːlɑːlˈɑː',r"(?i)tra-la-la"), w('tra','tɹˈɑːlˌæ(?!l)','tɹˌɑːlˈɑː',r"(?i)tra-la(?!-)"),
 w('cos','kˈɑːs','kˌʌz',r"(?i)[’'‘]cos\b"), w('Kanga','kˈæŋɡɚ ɹ','kˈæŋɡə ɹ'), w('Oo','ˈuːuːˌuːoʊˈoʊ','ˈuːˈaʊ',r"Ooooooo-ow"), w('Oo','ˈuːuːˌuː[oa]ʊ!','ˈuː!',r"Ooooooo!"),
 w('trepanned','tɹˈɛpænd','tɹəpˈænd'), w('underbrush','ˌʌndɚbɹˈʌʃ','ˈʌndɚbɹˌʌʃ'),
 # modern books: Indian and South African names and words
 w('Ammachi','æmˈætʃ','ʌmˈɑːtʃ'), w('Appachen','ˈæpæʃən','ˈʌpətʃən'), w('Amma\\b','ˈæmə(?!t)','ˈʌmə'), w('Appa\\b','ˈæpə(?!t)','ˈʌpə'), w('unniappam','ʌnnˈɪɐpˌæm','ˈʊnijˌʌpəm'),
 w('Sooraj','sˈɔːɹædʒ(?=z)','sˈuːɹɑːdʒɪ'), w('Sooraj','sˈɔːɹædʒ','sˈuːɹɑːdʒ'), w('Sringeri','sɹˈɪŋɚɹi','ʃɹɪŋɡˈeɪɹi'), w('Srinivas','sɹˈɪnɪvəz','ʃɹˌiːnivˈɑːs'), w('Parvatamma','pˈɑːɹvɐtˌæmə','pˌɑːɹvətˈʌmə'),
 w('Shivanna','ʃɪvˈænə','ʃɪvˈʌnə'), w('Doddooru','dˈɑːdɔːɹˌuː','dˈoʊduːɹˌuː'), w('barfi','bˈɑːɹfi','bˈɜːfi'), w('halwa','hˈælwə','hˈʌlwə'), w('langur','lˈæŋɡɚ','lʌŋɡˈʊɹ'), w('Malayalam','mˌæleɪˈɑːləm','mˌæləjˈɑːləm'),
 w('Ramesh','ɹˈeɪməʃ','ɹəmˈeɪʃ'), w('Jaya','dʒˈeɪə','dʒˈaɪə'), w('Mani\\b','mˈæni','mˈʌni'), w('civet','s~aɪvət','s~ɪvət'), w('sea bass','b~eɪs','b~æs'),
 w('Sizwe','sˈɪzwi(?=z)','sˈiːzweɪ'), w('Sizwe','sˈɪzwɪz','sˈiːzweɪz'), w('Sizwe','sˈɪzwi','sˈiːzweɪ'), w('Zanele','zˈeɪnəl','zɑːnˈeɪleɪ'), w('Nkanyezi','ˈɛŋkˈænɪˌɛzi','əŋkɑːnjˈeɪzi'), w('Ndlovu','ˌɛndˈiːlˈʌvuː','əndlˈoʊvuː'),
 w('Bhubezi','bjˈuːbɛzi','buːbˈeɪzi'), w('Makabela','mˈækeɪblə','mˌɑːkəbˈeɪlə'), w('Makau','mˈækaʊ','mɑːkˈaʊ'), w('Mme','ˌɛmˌɛmˈiː','əmˈeɪ'), w('Eish','ˈaɪʃ','ˈeɪʃ'), w('Wangari','wæŋɡˈɑːɹɹi','wɑːŋɡˈɑːɹi'),
 w('Yusuf','jˈuːsʌf','jˈuːsʊf'), w('Oupagrootjie','ˈuːpɐɡɹˌuːtdʒi','ˈoʊpəɡɹˌuːki'), w('Oupa','ˈuːpə','ˈoʊpɑː'), w('Ouma','ˈaʊmə','ˈoʊmɑː'), w('Safiya','sˈæfɪjə','səfˈiːjə'), w('Salie','sˈeɪli','sˈɑːli'),
 w('Ridwaan','ɹˈɪdwɑːn','ɹɪdwˈɑːn'), w('Muizenberg','mjˈuːɪzˌɛnbɜːɡ','mjˈuːzənbˌɜːɡ'), w('rondavel','ɹˈɑːndeɪvəl','ɹɑːndˈɑːvəl'), w('Tando','tˈændoʊ','tˈɑːndoʊ'),
 w('read','ɹ~iːd(?!i)','ɹ~ɛd',r"book she read"), w('use','j~uːs(?!t)','j~uːz',r"Lindi use as"), w('nyum','n~aɪəm','nj~ʌm'), w('Whaaat','w~ʌt','wˈʌːt'), w('Shhh','ˌɛsˌeɪtʃˌeɪtʃˈeɪtʃ','ʃːː'),
 # Matt's 16 StoryWeaver books: names, years, dinosaurs
 w('Ajji','ˈædʒi','ˈʌdʒiː'), w('Akka\\b','ˈækə','ˈʌkə'), w('Ammi\\b','ˈæmi','ˈʌmi'), w('Pappa','pˈæpə','pˈɑːpə'), w('Mamma','mˈæmə','mˈɑːmə'), w('Adhania','ɐdhˈeɪniə','ɑːdˈɑːniə'),
 w('Basant','bˈæsənt','bəsˈʌnt'), w('Chandesara','ʃˌændɪsˈɑːɹɹə','tʃˌʌndɪsˈɑːɹə'), w('Chikkappa','tʃˈɪkæpə','tʃɪkˈʌpə'), w('Drut','dɹˈʌt','dɹˈuːt'), w('Ghabru','ɡˈæbɹuː','ɡˈɑːbɹuː'), w('Jhabru','dʒˈæbɹuː','dʒˈɑːbɹuː'),
 w('Gol\\b','ɡˈɑːl','ɡˈoʊl'), w('Gumbaz','ɡˈʌmbæz','ɡʊmbˈɑːz'), w('Gumbazes','ɡˈʌmbeɪzᵻz','ɡʊmbˈɑːzᵻz'), w('Gul\\b','ɡˈʌl','ɡˈʊl'), w('Kanyakumari','kˈænɪˌækjuːmɚɹi','kˌʌnjəkʊmˈɑːɹi'), w('Mahesh','mˈæhɛʃ','məhˈeɪʃ'),
 w('Manju','mˈændʒuː','mˈʌndʒuː'), w('Mithun','mˈɪθʌn','mˈɪtʊn'), w('Munia','mjˈuːniə','mˈuːniə'), w('Ranj','ɹˈændʒ','ɹˈʌndʒ'), w('Ranjita','ɹændʒˈiːɾ[əɚ]','ɹəndʒˈiːtə'), w('Reyhaan','ɹˈeɪhɑːn','ɹeɪhˈɑːn'),
 w('Saarthi','sˈɑːɹθaɪ','sˈɑːɹti'), w('Sapna','sˈæpn[əɚ]','sˈʌpnə'), w('Vayu','vˈeɪuː','vˈɑːjuː'), w('Vikram','vˈɪkɹæm','vˈɪkɹəm'), w('Champa','tʃˈæmpə','tʃˈʌmpə'), w('babool','bˈæbuːl','bəbˈuːl'),
 w('datun','dˈætʌn','dɑːtˈuːn'), w('jalebis','dʒˈeɪlbɪs','dʒəlˈeɪbiz'), w('tulsi','tˈʌlsi','tˈʊlsi'), w('mithai','mˈɪɾaɪ','mɪtˈaɪ'), w('Mahi\\b','mˈɑːhaɪ','mˈɑːhi'), w('Ewwwww','jˈuːwə','ˈiːuː'), w('Kannada','kˈɑːnədə','kˈʌnədə'), w('gaillard','ɡˈeɪlɑːɹd','ɡˈæljɚd'), w('Sesotho','sɛsˈɑːθoʊ','sɛsˈuːtuː'), w('icky','ˈaɪki','ˈɪki'), w('Harr+umph','h[ˈæɑː]+ɹʌmf','hɚɹˈʌmf'),
 w('1870','wˈʌn θˈaʊzənd ˈeɪthˈʌndɹɪd sˈɛvənti','ˌeɪtˈiːn sˈɛvənti'), w('1677','wˈʌn θˈaʊzənd sˈɪkshˈʌndɹɪd sˈɛvənti sˈɛvən','sˌɪkstˈiːn sˌɛvənti sˈɛvən'), w('2563','tˈuː θˈaʊzənd fˈaɪvhˈʌndɹɪd sˈɪksti θɹˈiː','twˈɛnti fˈaɪv sˈɪksti θɹˈiː'), w('Ornithomimus','[ˈˌ]?ɔːɹnɪθ\\S*?mɪməs','ˌɔːɹnɪθəmˈaɪməs'), w('Pentaceratops','pˈɛntɐs\\S*ɑːps','pˌɛntəsˈɛɹətˌɑːps'), w('Quetzalcoatlus','k\\w*ts\\S*l[əʌ]s','kˌɛtsəlkoʊˈætləs'),
 w('Micropachy','mˌaɪkɹoʊpˌækɪsˌɛfɐləsˈɔːɹəs','mˌaɪkɹoʊpˌækisˌɛfəloʊsˈɔːɹəs'), w('Therizino','ðɚɹˌɪzɪnəsˈɔːɹəs','θˌɛɹəzˌiːnoʊsˈɔːɹəs'), w('Argentinosaurus','ˌɑːɹdʒəntˌɪnəsˈɔːɹəs','ˌɑːɹdʒəntˌiːnoʊsˈɔːɹəs'), w('Shuvuuia','ʃjuːvˈuːiə','ʃuːvˈuːiːə'), 
 w('close','kl~oʊs(?![ɚt])','kl~oʊz',r"which open and close"), w('use','j~uːs(?!t)','j~uːz',r"Rabbit use for|astronauts use a|India use a|You can use it"),
 w('or-nith',r'(?<=ðˈɪs: ).*?(?=\.|$)|(?<=ðɪs: ).*?(?=\.|$)','ˌɔːɹ nɪθ oʊ mˈaɪ məs',r"(?i)this: or-nith"), w('HAD-roh',r'(?<=ðˈɪs: ).*?(?=\.|$)|(?<=ðɪs: ).*?(?=\.|$)','hˈæd ɹoʊ sˌɔːɹ',r"(?i)this: HAD-roh"), w('pen-tuh',r'(?<=ðˈɪs: ).*?(?=\.|$)|(?<=ðɪs: ).*?(?=\.|$)','pˌɛn tə sˈɛɹ ə tˌɑːps',r"(?i)this: pen-tuh"), w('ket-sul',r'(?<=ðˈɪs: ).*?(?=\.|$)|(?<=ðɪs: ).*?(?=\.|$)','kˌɛt səl koʊ ˈæt ləs',r"(?i)this: ket-sul"), w('my-kroh',r'(?<=ðˈɪs: ).*?(?=\.|$)|(?<=ðɪs: ).*?(?=\.|$)','mˌaɪ kɹoʊ pˌæk iː sˈɛf ə loʊ sˈɔːɹ əs',r"(?i)this: my-kroh"), w('thair-uh',r'(?<=ðˈɪs: ).*?(?=\.|$)|(?<=ðɪs: ).*?(?=\.|$)','θˌɛɹ ə zˈiːn oʊ sˈɔːɹ əs',r"(?i)this: thair-uh"), w('ar-jen',r'(?<=ðˈɪs: ).*?(?=\.|$)|(?<=ðɪs: ).*?(?=\.|$)','ˌɑːɹ dʒən tˈiːn oʊ sˈɔːɹ əs',r"(?i)this: ar-jen"), w('shoo-VOO',r'(?<=ðˈɪs: ).*?(?=\.|$)|(?<=ðɪs: ).*?(?=\.|$)','ʃuː vˈuː iː ə',r"(?i)this: shoo-VOO"), 
]
# (sentence, sounds) -> right sounds; "done" collects the rules that found their word but not the wrong sound
def fix(text,ph,done=None):
    for t,bad,good in RULES:
        if t.search(text):
            ph,n=bad.subn(good,ph)
            if done is not None: done.append((t.pattern,n))
    return ph
# noises that were being spelled out letter by letter
NOISES={'Brrrmm! Brrrrrmmmm!':'Brum! Brum!','Bzzz':'Buzz','Ewwwww':'Eww','Harrrrrumph':'Harrumph','Harrrumph':'Harrumph','Shhhh!':'Shhh!','Thooo':'Thoo','Dr. Sheffield':'Doctor Sheffield','A-ha!':'Ah-hah!',
 'scr-r-ritch':'skritch','G-r-r-miaw':'Gurr-miaow','Miaw-ger-r-w-s-s-ch':'Miaow-gurr-wush','sizz-z-zled':'sizzled','Cuck-cuck-cuck-cur-r-r-cuck-k-k':'Cuck-cuck-cuck-cur-cuck',
 'H’m’m':'Hmm','HA!':'Ha!','Baa-a-a-a-a':'Baa',
 # Winnie-the-Pooh
 '“?”':'Hmm?','“? ?”':'Hmm? Hmm?','“!!!!!!”':'Oh!','bang!!!???!!!':'Bang!','hipy papy bthuthdth thuthda bthuthdy.':'Hippy pappy buthuthduth, thuthda, buthuthdee.',
 'ples ring IF AN rnser IS reqird':'Please ring if an answer is required','plez cnoke IF AN rnsr IS not reqid':'Please knock if an answer is not required',
 'AS—I—was—saying':'As, I, was, saying','T. W.':'T W','a—a—a Woozle':'uh, uh, a Woozle','me sw—':'me swih, ','F.O.P.':'F O P','R.C.':'R C','P.D.':'P D','E.C.':'E C','T.F.':'T F','H—hup':'Hup','W-w-what':'Wuh, wuh, what','N-no':'Nuh, no','bonhommy':'bonnommy','Bon-hommy':'Bonnommy','butteredtoast':'buttered toast',
 # modern books
 'A-HA':'Ah-hah','I knew IT':'I knew it','I AM the':'I am the','smells SO good':'smells so good','it’s MY smile':'it’s my smile','Grrrrrr':'Gurr',
 **{a:b for a,b in [x.split('=') for x in 'drring-drring=dring-dring|grrrumph=grumph|brrrrrr=burr|grrrrrraaaaate=grate|grrrrrr=gurr|frrrrrrrruuuit=fruit|scrrrunch=scrunch|thummmp-thummmp=thump-thump|dhadaaam=da-dahm|dhum-dhum=doom-doom|ayieeee=eye-yee|aaaooon=ah-oon|againnnn=again|gaaah=gah|Paaa=Pah|Paoon=Pah-oon|pleeeeeaase=please|fooossh=foosh|whooosh=whoosh|oooof=oof|eeek=eek|khadaaak=kuh-dahk|khatak=kuh-tahk|uffff=uff|uggggh=ugh|Whaaat=What|Wheeeee=Whee|noooo=no|nooo=no|mooo=moo|Baaaaaa=Baa|Ummm=Um|Ohhh=Oh|Hehehe=Hee hee hee|Hahaha=Ha ha ha|hahaha=ha ha ha|craankk=crank'.split('|')]}}

WORDS=re.compile('|'.join('(?:'+t.pattern.replace('(?i)','')+')' for t,_,_ in RULES),re.I)   # quick check: does any rule look at this sentence

# sentences to say slower than the usual .9: Pooh's hum in chapter 2, and a short shout in Dinky Ducklings
def pace(text): return .72 if re.match(r'Tra-la-la, tra-la-la,\s*\n|Tiddle-iddle|“Oh, Puddle, look',text) else .9
