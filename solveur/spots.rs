// Résout un flop, y joue des mains au hasard selon la stratégie trouvée, et écrit des décisions avec leur corrigé.
// args : range_oop range_ip flop pot tapis tailles_flop graine nombre sortie
use postflop_solver::*;use std::fmt::Write;
struct R(u64);impl R{fn f(&mut self)->f32{self.0^=self.0<<13;self.0^=self.0>>7;self.0^=self.0<<17;(self.0>>40) as f32/16777216.}
 fn poids(&mut self,w:&[f32])->Option<usize>{let t:f32=w.iter().sum();if t<=0.{return None}let mut x=self.f()*t;for(i,v) in w.iter().enumerate(){x-=v;if x<0.&&*v>0.{return Some(i)}}w.iter().rposition(|v|*v>0.)}}
fn main(){let a:Vec<String>=std::env::args().collect();let pot:i32=a[4].parse().unwrap();let st:i32=a[5].parse().unwrap();let mut r=R(a[7].parse::<u64>().unwrap()*0x9E3779B97F4A7C15|1);for _ in 0..20{r.f();}let nb:usize=a[8].parse().unwrap();
 let z=|x:&str|BetSizeOptions::try_from((x,"2.7x, a")).unwrap();let(b,t,v)=(z(&a[6]),z("66%"),z("50%, a"));let fl=flop_from_str(&a[3]).unwrap();
 let cc=CardConfig{range:[a[1].parse().expect("oop"),a[2].parse().expect("ip")],flop:fl,turn:NOT_DEALT,river:NOT_DEALT};
 let tc=TreeConfig{initial_state:BoardState::Flop,starting_pot:pot,effective_stack:st,rake_rate:0.,rake_cap:0.,flop_bet_sizes:[b.clone(),b],turn_bet_sizes:[t.clone(),t],river_bet_sizes:[v.clone(),v],turn_donk_sizes:None,river_donk_sizes:None,add_allin_threshold:1.0,force_allin_threshold:0.2,merging_threshold:0.1};
 let mut g=PostFlopGame::with_config(cc,ActionTree::new(tc).unwrap()).unwrap();let go=g.memory_usage().1 as f64/1e9;if go>5.5{eprintln!("trop gros {:.1} Go",go);std::process::exit(2)}
 g.allocate_memory(true);let e=solve(&mut g,200,pot as f32*0.01,false);eprintln!("memoire {:.2} Go, precision {:.2} %",go,100.*e/pot as f32);
 let mut out=format!("{{\"precision\":{:.2},\"spots\":[",100.*e/pot as f32);let mut n=0;let mut vus=std::collections::HashSet::new();
 for _ in 0..nb*30{if n>=nb{break}g.back_to_root();
  let c=[g.private_cards(0).to_vec(),g.private_cards(1).to_vec()];let w0=g.initial_weights(0).to_vec();let w1=g.initial_weights(1).to_vec();
  let i=r.poids(&w0).unwrap();let x=c[0][i];let q:Vec<f32>=c[1].iter().zip(&w1).map(|(y,w)|if y.0==x.0||y.0==x.1||y.1==x.0||y.1==x.1{0.}else{*w}).collect();let j=match r.poids(&q){Some(j)=>j,None=>continue};let y=c[1][j];
  let mut mort=vec![x.0,x.1,y.0,y.1,fl[0],fl[1],fl[2]];let main=[i,j];let he=(r.f()*2.) as usize;
  let mut l:Vec<String>=vec![];let mut noeuds:Vec<(Vec<usize>,Vec<String>,usize)>=vec![];let mut rue=0;
  while !g.is_terminal_node(){
   if g.is_chance_node(){let k=loop{let k=(r.f()*52.) as u8;if !mort.contains(&k)&&k<52{break k}};mort.push(k);g.play(k as usize);l.push(card_to_string(k).unwrap());rue+=1;continue}
   let p=g.current_player();let ac=g.available_actions();if ac.len()>1&&p==he&&!l.is_empty(){noeuds.push((g.history().to_vec(),l.clone(),rue))}
   let s=g.strategy();let m=g.private_cards(p).len();let f:Vec<f32>=(0..ac.len()).map(|x|s[x*m+main[p]]).collect();let x=r.poids(&f).unwrap_or(0);l.push(format!("{:?}",ac[x]));g.play(x)}
  if noeuds.is_empty(){continue}let pw:Vec<f32>=noeuds.iter().map(|n|[1.,2.,3.][n.2]).collect();let(hi,li,_)=noeuds[r.poids(&pw).unwrap()].clone();
  let cle=format!("{:?}{}",hi,main[he]);if !vus.insert(cle){continue}
  g.apply_history(&hi);g.cache_normalized_weights();let p=he;let ac=g.available_actions();let m=g.private_cards(p).len();let k=main[p];let s=g.strategy();let ev=g.expected_values_detail(p);let eq=g.equity(p)[k];let hh=holes_to_strings(g.private_cards(p)).unwrap();let vh=holes_to_strings(g.private_cards(1-p)).unwrap();
  let F:Vec<f32>=(0..ac.len()).map(|x|s[x*m+k]).collect();let V:Vec<f32>=(0..ac.len()).map(|x|ev[x*m+k]).collect();
  // écarte les décisions sans enjeu
  let mx=V.iter().cloned().fold(f32::MIN,f32::max);let mn=V.iter().cloned().fold(f32::MAX,f32::min);if mx-mn<20.||!mx.is_finite(){continue}
  if n>0{out.push(',')}n+=1;
  write!(out,"\n{{\"p\":{},\"h\":\"{}\",\"l\":{:?},\"a\":{:?},\"f\":{:.3?},\"ev\":{:.1?},\"eq\":{:.3},\"v\":{{",p,hh[k],li,ac.iter().map(|x|format!("{:?}",x)).collect::<Vec<_>>(),F,V,eq).unwrap();
  let u=g.weights(1-p).to_vec();let mut o=false;for c in 0..vh.len(){if u[c]<0.01{continue}if o{out.push(',')}o=true;write!(out,"\"{}\":{:.2}",vh[c],u[c]).unwrap()}out.push_str("},\"r\":{");o=false;
  for x in 0..ac.len(){if !matches!(ac[x],Action::Bet(_)|Action::Raise(_)|Action::AllIn(_)){continue}
   g.play(x);if g.is_terminal_node()||g.is_chance_node(){g.apply_history(&hi);continue}
   let a2=g.available_actions();let s2=g.strategy();let u=g.weights(1-p).to_vec();let q=vh.len();let co=a2.iter().position(|x|*x==Action::Fold);if o{out.push(',')}o=true;write!(out,"\"{}\":{{",x).unwrap();let mut o2=false;
   for c in 0..q{if u[c]<0.01{continue}if o2{out.push(',')}o2=true;write!(out,"\"{}\":{:.2}",vh[c],co.map_or(0.,|f|s2[f*q+c])).unwrap()}out.push('}');g.apply_history(&hi)}
  out.push_str("}}")}
 out.push_str("]}");std::fs::write(&a[9],out).unwrap();eprintln!("{} spots",n)}
