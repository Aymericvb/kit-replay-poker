// Résout un flop puis suit une ligne d'actions. Écrit la stratégie de chaque étape en JSON.
// args : range_oop range_ip flop pot tapis tailles_oop tailles_ip ligne main sortie
use postflop_solver::*;
use std::fmt::Write;
use std::collections::BTreeMap;
fn classe(s:&str)->String{let b:Vec<char>=s.chars().collect();let r="23456789TJQKA";let(mut a,mut c)=((b[0],b[1]),(b[2],b[3]));if r.find(a.0)<r.find(c.0){std::mem::swap(&mut a,&mut c)}
 if a.0==c.0{format!("{}{}",a.0,c.0)}else{format!("{}{}{}",a.0,c.0,if a.1==c.1{'s'}else{'o'})}}
fn main(){
 let a:Vec<String>=std::env::args().collect();let pot:i32=a[4].parse().unwrap();let st:i32=a[5].parse().unwrap();
 let b=|x:&str|BetSizeOptions::try_from((x,"2.7x, a")).expect("tailles");let (o,i)=(b(&a[6]),b(&a[7]));
 let cc=CardConfig{range:[a[1].parse().expect("range hors de position"),a[2].parse().expect("range en position")],flop:flop_from_str(&a[3]).expect("flop"),turn:NOT_DEALT,river:NOT_DEALT};
 let tc=TreeConfig{initial_state:BoardState::Flop,starting_pot:pot,effective_stack:st,rake_rate:0.,rake_cap:0.,flop_bet_sizes:[o.clone(),i.clone()],turn_bet_sizes:[o.clone(),i.clone()],river_bet_sizes:[o,i],turn_donk_sizes:None,river_donk_sizes:None,add_allin_threshold:1.0,force_allin_threshold:0.2,merging_threshold:0.1};
 let mut g=PostFlopGame::with_config(cc,ActionTree::new(tc).unwrap()).unwrap();let go=g.memory_usage().1 as f64/1e9;eprintln!("mémoire {:.2} Go",go);if go>6.0{eprintln!("Trop gros : réduire les ranges ou les tailles.");std::process::exit(2)}
 g.allocate_memory(true);let e=solve(&mut g,400,pot as f32*0.008,false);eprintln!("précision {:.2} % du pot",100.*e/pot as f32);
 let me:Vec<String>=vec![a[9][0..2].to_string(),a[9][2..4].to_string()];let mut out=String::from("[");let mut done=vec![];
 let mut l:Vec<&str>=a[8].split(',').filter(|x|!x.is_empty()).collect();l.push("");
 for (n,t) in l.iter().enumerate(){
  if g.is_terminal_node(){break}
  if !g.is_chance_node(){
   g.cache_normalized_weights();let p=g.current_player();let ac=g.available_actions();let h=holes_to_strings(g.private_cards(p)).unwrap();let s=g.strategy();let w=g.normalized_weights(p).to_vec();let eq=g.equity(p);let ev=g.expected_values(p);let k=h.len();let tw:f32=w.iter().sum();
   if n>0&&out.len()>1{out.push_str(",\n")}
   write!(out,"{{\"apres\":\"{}\",\"joueur\":\"{}\",\"actions\":{:?},\"range\":{:?}",done.join(","),if p==0{"hors de position"}else{"en position"},ac.iter().map(|x|format!("{:?}",x)).collect::<Vec<_>>(),(0..ac.len()).map(|x|((0..k).map(|c|w[c]*s[x*k+c]).sum::<f32>()/tw*1000.).round()/10.).collect::<Vec<_>>()).unwrap();
   if let Some(c)=(0..k).find(|&c|me.iter().all(|m|h[c].contains(m.as_str()))){write!(out,",\"main\":{{\"frequences\":{:?},\"equite\":{:.1},\"ev\":{:.1},\"poids\":{:.4}}}",(0..ac.len()).map(|x|(s[x*k+c]*1000.).round()/10.).collect::<Vec<_>>(),eq[c]*100.,ev[c],w[c]).unwrap()}
   // moyenne par type de main : poids, équité, EV, fréquence de chaque action
   let mut m:BTreeMap<String,Vec<f32>>=BTreeMap::new();
   for c in 0..k{if w[c]<=1e-6{continue}let e=m.entry(classe(&h[c])).or_insert(vec![0.;3+ac.len()]);e[0]+=w[c];e[1]+=w[c]*eq[c];e[2]+=w[c]*ev[c];for x in 0..ac.len(){e[3+x]+=w[c]*s[x*k+c]}}
   let q:Vec<String>=m.iter().filter(|(_,v)|v[0]/tw>1e-4).map(|(n,v)|format!("\"{}\":[{:.2},{:.1},{:.1}{}]",n,100.*v[0]/tw,100.*v[1]/v[0],v[2]/v[0],v[3..].iter().map(|x|format!(",{:.0}",100.*x/v[0])).collect::<String>())).collect();
   write!(out,",\"grille\":{{{}}}",q.join(",")).unwrap();
   out.push('}');
  }
  if t.is_empty(){break}
  if g.is_chance_node(){g.play(card_from_str(t).expect("carte attendue dans la ligne") as usize)}
  else{let ac=g.available_actions();let f=|q:&dyn Fn(&Action)->bool|ac.iter().position(|x|q(x));
   let x=match *t{"x"=>f(&|x|*x==Action::Check),"c"=>f(&|x|*x==Action::Call),"f"=>f(&|x|*x==Action::Fold),"a"=>Some(ac.len()-1),_=>{let v:i32=t[1..].parse().expect("action inconnue");
     let m=|x:&Action|match x{Action::Bet(y)|Action::Raise(y)|Action::AllIn(y)=>Some((*y-v).abs()),_=>None};(0..ac.len()).filter(|&q|m(&ac[q]).is_some()).min_by_key(|&q|m(&ac[q]).unwrap())}}.expect("action impossible ici");
   g.play(x)}
  done.push(t.to_string());
 }
 out.push(']');std::fs::write(&a[10],out).unwrap();
}
