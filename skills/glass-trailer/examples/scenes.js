// The trailer, shot by shot. w('bite id', n) = the second when word n of that bite is said (cut.py prints the numbers).
// shot(start, scene). A shot lasts until the next one starts. Rules of thumb: about half plain speaker, half graphics.
shot(0, speaker('open'));

// ---- a scene written for this script, from the kit (not a recipe) ----
shot(w('open',4)-.05, (L,s)=>{
  const m=mesh(L,1), b=bloom(L), W=world(L), title=word(W,'Your big idea','left:0;width:1920px;text-align:center;top:420px;font-size:210px'), under=small(W,'one short line that explains it','left:0;width:1920px;text-align:center;top:680px;font-size:60px');
  sf('whoosh',s.a); sf('lt',s.a+.1);
  return t=>{ m(t); b(t-s.a); cam(W,[[0,960,540,1.05]],t,.05,s.a); title(t,s.a+.1); under(t,s.a+.6); };
});

shot(PC.react.t0-.04, R.splitIntro({bite:'react', left:{spk:'A',name:'Host Name'}, right:{spk:'B',name:'Guest Name'}}));
shot(PC.react.t1+.2, R.endCard({line1:'The question', line2:'of this episode?', people:[], items:[]}));

captions([
  // [bite id, first word, last word, 'the words with the *key *ones marked']
]);
