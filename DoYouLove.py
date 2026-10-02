import difflib
print("""YOU DEFEATED THE ENEMY, BUT NOW ITS BACK UP. WHATS GOING ON?

How do those cyborgs keep coming back?
The Sinners were discussing.


\"Perhaps those beings are not alive.
That way. they would not be able to die.\"


\"No, we're not getting philosophical here.\"
\"Hmm~ To me, it looked like rebuilding a brick wall.\"


\"...I think I'm hearing something from that factory in the back.\"


The group turned their gaze to the factory behind the cyborgs.
Matallic clanking could be heard from the place that was quiet until moments ago.""")

OP1= "[[Investigate the factory]]"

OP2= "[[We can't walk into unkown danger like that. Keep fighting them.]]"



Op= input(f"""Maybe you should take a look at that shady facility


{OP1}

{OP2}
""").lower().strip()

close_matches = difflib.get_close_matches(Op, [OP1, OP2], cutoff=0.2)

if Op in OP1:
    print("""You decided to check out the factory.
But you might want to do something about the cyborgs first, just to be safe.

Perhapse you could earn enough time to get through by incapacitating the biggest one?""")

elif Op in OP2:
    print("""\"Do we really have to crawl into a place like that?"

One sinner spoke bluntly
They make a good point. No need to take risks.
If they keep coming back. we'll just keep on beating them until they don't.""")

else:
    print("Please select a valid answer")

