// Résout un flop et écrit, pour plusieurs lignes, la stratégie et l'EV de chaque main du joueur à parler, et la range adverse.
// args : range_oop range_ip flop pot tapis tailles relance lignes(séparées par ;) sortie
use postflop_solver::*;use std::fmt::Write;
fn main(){let a:Vec<String>=std::env::args().collect();let pot:i32=a[4].parse().unwrap();let st:i32=a[5].parse().unwrap();
 let b=BetSizeOptions::try_from((a[6].as_str(),a[7].as_str())).unwrap();let t=BetSizeOptions::try_from(("66%",a[7].as_str())).unwrap();let v=BetSizeOptions::try_from(("66%","a")).unwrap();
 let cc=CardConfig{range:[a[1].parse().expect("oop"),a[2].parse().expect("ip")],flop:flop_from_str(&a[3]).unwrap(),turn:NOT_DEALT,river:NOT_DEALT};
 let tc=TreeConfig{initial_state:BoardState::Flop,starting_pot:pot,effective_stack:st,rake_rate:0.,rake_cap:0.,flop_bet_sizes:[b.clone(),b],turn_bet_sizes:[t.clone(),t],river_bet_sizes:[v.clone(),v],turn_donk_sizes:None,river_donk_sizes:None,add_allin_threshold:1.0,force_allin_threshold:0.2,merging_threshold:0.1};
 let mut g=PostFlopGame::with_config(cc,ActionTree::new(tc).unwrap()).unwrap();eprintln!("memoire {:.2} Go",g.memory_usage().1 as f64/1e9);g.allocate_memory(true);let e=solve(&mut g,250,pot as f32*0.01,false);eprintln!("precision {:.2} %",100.*e/pot as f32);
 let mut o=String::from("{");
 for l in a[8].split(';'){g.back_to_root();let mut ok=true;let mut fr=vec![];
  for t in l.split(','){if g.is_terminal_node(){ok=false;break}
   if g.is_chance_node(){g.play(card_from_str(t).unwrap() as usize);continue}
   let ac=g.available_actions();let x=match t{"x"=>ac.iter().position(|x|*x==Action::Check),"c"=>ac.iter().position(|x|*x==Action::Call),
    _=>{let q:Vec<usize>=(0..ac.len()).filter(|&i|matches!(ac[i],Action::Bet(_)|Action::Raise(_)|Action::AllIn(_))).collect();let k:usize=t[1..].parse().unwrap();q.get(k).copied()}};
   if let Some(x)=x{g.cache_normalized_weights();let p=g.current_player();let s=g.strategy();let w=g.normalized_weights(p);let n=w.len();let tw:f32=w.iter().sum();let f=(0..n).map(|c|w[c]*s[x*n+c]).sum::<f32>()/tw;fr.push(format!("[\"{:?}\",{:.3}]",ac[x],f).replace("\"[","["));g.play(x)}else{ok=false;break}}
  if !ok||g.is_terminal_node()||g.is_chance_node(){continue}
  g.cache_normalized_weights();let p=g.current_player();let ac=g.available_actions();let h=holes_to_strings(g.private_cards(p)).unwrap();let s=g.strategy();let w=g.normalized_weights(p).to_vec();let q=g.equity(p);let ev=g.expected_values_detail(p);let n=h.len();
  if o.len()>1{o.push_str(",\n")}write!(o,"\"{}\":{{\"p\":{},\"a\":{:?},\"fr\":[{}],\"m\":{{",l,p,ac.iter().map(|x|format!("{:?}",x)).collect::<Vec<_>>(),fr.join(",")).unwrap();let mut z=false;
  for c in 0..n{if w[c]<1e-5{continue}if z{o.push(',')}z=true;write!(o,"\"{}\":[{:.4},{:.3}",h[c],w[c],q[c]).unwrap();for x in 0..ac.len(){write!(o,",{:.2},{:.1}",s[x*n+c],ev[x*n+c]).unwrap()}o.push(']')}
  let u=g.weights(1-p).to_vec();let j=holes_to_strings(g.private_cards(1-p)).unwrap();o.push_str("},\"v\":{");z=false;for c in 0..j.len(){if u[c]<0.004{continue}if z{o.push(',')}z=true;write!(o,"\"{}\":{:.3}",j[c],u[c]).unwrap()}o.push_str("}}")}
 o.push('}');std::fs::write(&a[9],o).unwrap()}
