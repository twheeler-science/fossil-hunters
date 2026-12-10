"""Test the actual Web Audio scheduler and a rendered loop for every zone."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
 for width in (1366,390):
  page=b.new_page(viewport={'width':width,'height':820},has_touch=width<500)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.add_init_script("""if(!sessionStorage.soundcheck){
    localStorage.setItem('fh-deep-v03',JSON.stringify({bank:700,master:true,completed:[1],museum:{},layers:[0,1,2]}));
    sessionStorage.soundcheck='true';
  }""")
  page.goto(Path(sys.argv[1]).resolve().as_uri())
  btn=lambda label:page.get_by_role('button',name=label,exact=True)
  btn('Music: on').click();expect(btn('Music: off')).to_be_visible()
  btn('Music: off').click()
  page.wait_for_function("musicCtx?.state==='running'&&musicTheme==='mine'&&musicStep>1")
  assert page.evaluate('lastMusicGain>0')
  # First dive plays an actual packaged Mr. Wheeler clip; the music dips but is not muted.
  btn('▼ Drill').click()
  page.wait_for_function("voiceClip&&!voiceClip.paused&&lastMusicGain>0&&lastMusicGain<.07")
  page.wait_for_function("lastMusicGain===.28",timeout=12000)
  if page.get_by_role('button',name='Continue',exact=True).is_visible():btn('Continue').click()
  btn('Return to base').click()
  for i,zone in [(1,'canyon'),(2,'timeline'),(3,'forest'),(0,'mine')]:
   page.locator('#expedition').select_option(str(i))
   page.wait_for_function("(z)=>musicTheme===z&&musicStep>=1",arg=zone)
   assert page.locator('#music').get_attribute('title')==page.evaluate('(z)=>themes[z].name',zone)
  btn('Enter Fossil Museum').click()
  page.wait_for_function("musicTheme==='museum'&&musicStep>=1")
  btn('Back to base').click()
  btn('Enter Rig Workshop').click()
  page.wait_for_function("musicTheme==='workshop'&&musicStep>=1")
  btn('Sound Effects: on').click()
  assert page.evaluate('!sound&&musicEnabled')
  page.locator('#musicVolume').fill('0')
  page.wait_for_function('lastMusicGain===0')
  page.locator('#musicVolume').fill('44')
  page.wait_for_function('lastMusicGain===.44')
  btn('Music: on').click()
  expect(btn('Music: off')).to_be_visible()
  assert page.evaluate('lastMusicGain===0&&!sound&&localStorage["fh-music-volume"]==="44"')
  page.reload()
  expect(btn('Music: off')).to_be_visible()
  expect(btn('Sound Effects: off')).to_be_visible()
  assert not errors,errors
  if width>500:
   signals=page.evaluate("""async()=>{
    const out={};const rate=24000;
    for(const [zone,song] of Object.entries(themes)){
      const per=song.style==='chamber'?6:8, beats=per*4, dt=30/song.bpm;
      const ctx=new OfflineAudioContext(1,Math.ceil(rate*(beats*dt+1.5)),rate);
      const synth=musicSynth(ctx,ctx.destination);
      for(let i=0;i<beats;i++)renderMusicStep(song,i,.08+i*dt+(i%2?(song.swing||0)*dt:0),synth);
      const samples=(await ctx.startRendering()).getChannelData(0);
      let energy=0,peak=0,checksum=0;
      for(let i=0;i<samples.length;i++){const s=samples[i];if(!Number.isFinite(s))throw Error('invalid output');energy+=s*s;peak=Math.max(peak,Math.abs(s));checksum+=s*Math.sin(i*.0457);}
      out[zone]={peak,rms:Math.sqrt(energy/samples.length),checksum};
    }return out
   }""")
   assert len(signals)==7
   assert len({round(s['checksum'],7) for s in signals.values()})==7
   assert all(.015<s['peak']<.77 and .002<s['rms']<.2 for s in signals.values()),signals
   print('Offline render peaks/RMS:',{k:(round(v['peak'],3),round(v['rms'],3)) for k,v in signals.items()})
 b.close()
print('PASS: four distinct expedition themes, museum and garage transitions, seven clean audio renders, music/effects independence, volume and mute persistence.')
