from django.core.management.base import BaseCommand
from game.models import GameLevel
class Command(BaseCommand):
 def handle(self,*a,**k):
  data=[(1,'First Steps','Easy','123456708',120,'Move the 8 into the blank space.'),(2,'Corner Challenge','Easy-Medium','123450786',150,'Work on the bottom row carefully.'),(3,'Smart Moves','Medium','123405786',180,'Plan a few moves ahead.'),(4,'Master Puzzle','Hard','724506831',240,'Use systematic moves and study A* if needed.')]
  for n,name,d,s,t,h in data:GameLevel.objects.update_or_create(level_number=n,defaults={'level_name':name,'difficulty':d,'initial_state':s,'time_limit':t,'hint_text':h,'is_active':True})
  self.stdout.write(self.style.SUCCESS('4 playable levels are ready.'))
