"""Local research receipts. Records evidence; never runs experiments or certifies science."""
from __future__ import annotations
import argparse,contextlib,hashlib,json,math,os,pathlib,re,sys,uuid
from datetime import datetime,timezone
P=pathlib.Path
STAGES={'orientation','framing','literature','design','baseline','experiment','analysis','writing','review','presentation','archive'}
DATA_KINDS={'simulated','public','real_acquisition'}
STATUSES={'completed','failed','interrupted'}
def now():return datetime.now(timezone.utc).isoformat()
def digest(path):
 h=hashlib.sha256()
 with P(path).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def links(path):
 path=P(path).absolute()
 for p in [path,*path.parents]:
  if p.is_symlink() or getattr(p,'is_junction',lambda:False)():raise ValueError('Linked paths are not accepted: '+str(p))
 return path

def root_path(root):
 root=links(root)
 if not root.is_dir():raise ValueError('Workspace directory is missing')
 return root.resolve()
def local(root,name,exists=True):
 root=root_path(root)
 if not isinstance(name,str) or not name.strip() or P(name).is_absolute() or pathlib.PureWindowsPath(name).drive or '\\' in name or '..' in pathlib.PurePosixPath(name).parts:raise ValueError('Use a nonempty workspace-relative forward-slash path')
 path=links(root/name)
 if not path.resolve().is_relative_to(root):raise ValueError('Path escapes this project')
 if exists and not path.is_file():raise FileNotFoundError(name)
 return path

def load_json(path):
 with P(path).open(encoding='utf8') as f:return json.load(f)
def write_new(path,data):
 links(path);text=json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+'\n'
 with P(path).open('x',encoding='utf8') as f:f.write(text)
def identifier(value):
 if not isinstance(value,str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}',value):raise ValueError('Invalid record identifier')
 return value
def required(value,label):
 if not isinstance(value,str) or not value.strip():raise ValueError(label+' is required')
 return value
@contextlib.contextmanager
def lock(root):
 p=local(root,'.workspace.lock',False)
 try:fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
 except FileExistsError:raise ValueError('Workspace is busy; do not delete an active lock')
 try:
  os.write(fd,str(os.getpid()).encode());os.close(fd);yield
 finally:p.unlink(missing_ok=True)
def init_project(root,title,domain,source_links=None):
 root=links(root);required(title,'title');required(domain,'domain')
 if root.exists() and (not root.is_dir() or any(root.iterdir())):raise FileExistsError('Use a new or empty regular workspace; existing material is never overwritten')
 root.mkdir(parents=True,exist_ok=True)
 for d in ['plans','runs','data','figures','claims','sources','reports','presentation']:local(root,d,False).mkdir()
 state={'schema_version':1,'project_id':str(uuid.uuid4()),'title':title,'domain':domain,'mode':'teaching','stage':'orientation','question':'尚未选择研究问题','last_decision':'尚未作选题决定','created_at':now(),'updated_at':now(),'source_links':source_links or [],'permissions':{'external_upload':False,'paid_services':False,'autonomous_loop':False,'hardware_control':False},'scientific_status':'not established'}
 write_new(root/'project.json',state)
 notes={'FOCUS.md':'# 当前问题\n\n尚未选定问题。先确认目标、已有资料、时间与设备，再比较候选方向。\n','NOTEBOOK.md':'# 实验笔记\n\n每次记录：问什么／预期／实际发现／这意味着什么／下一步。失败和中断也保留。\n','DECISIONS.md':'# 决策记录\n\n记录日期、选择、证据、替代方案、参与决定的人与仍未知的事项。\n','NEXT.md':'# 下一步\n\n先阅读 project.json、FOCUS.md 和最近运行记录；不能根据文件夹存在宣称项目已完成。\n','sources/README.md':'# 来源\n\n保存题录、检索式、访问日期、阅读范围及支持的论断。用户原始资料只引用原位置，不迁移、不覆盖。\n'}
 for name,text in notes.items():
  with local(root,name,False).open('x',encoding='utf8') as f:f.write(text)
 return state
def load_state(root):
 s=load_json(local(root,'project.json'))
 if s.get('schema_version')!=1 or not s.get('project_id'):raise ValueError('Unsupported or invalid workspace schema')
 return s

def update_focus(root,question,stage,decision):
 if stage not in STAGES:raise ValueError('Unknown stage')
 required(question,'question');required(decision,'decision')
 with lock(root):
  s=load_state(root);s.update(question=question,stage=stage,last_decision=decision,updated_at=now())
  target=local(root,'project.json');tmp=local(root,'.project-'+uuid.uuid4().hex+'.json',False);write_new(tmp,s);os.replace(tmp,target)
 return s

def fingerprint(root,names):
 return [{'path':n,'sha256':digest(local(root,n)),'bytes':local(root,n).stat().st_size} for n in dict.fromkeys(names)]
def validate_metrics(metrics):
 if not isinstance(metrics,dict):raise ValueError('Metrics must be an object')
 for name,m in metrics.items():
  if not isinstance(m,dict) or not isinstance(m.get('value'),(int,float)) or isinstance(m.get('value'),bool) or not math.isfinite(m['value']):raise ValueError('Metric must contain a finite numerical value')
  required(m.get('unit'),'metric unit')
 return metrics
def load_run(root,run_id):
 try:return load_json(local(root,'runs/'+identifier(run_id)+'.json'))
 except FileNotFoundError as e:raise ValueError('Unknown run: '+str(run_id)) from e

def register_run(root,run_id,data_kind,status,plan,artifacts,metrics,expectation,observation='',command=None,metrics_source=None,simulation_scope=None):
 identifier(run_id)
 if data_kind not in DATA_KINDS or status not in STATUSES:raise ValueError('Unknown data kind or run status')
 if data_kind=='simulated':
  simulation_scope='software_acceptance' if simulation_scope is None else simulation_scope
  if not isinstance(simulation_scope,str) or simulation_scope not in {'software_acceptance','scientific_model'}:raise ValueError('Invalid simulation scope')
 elif simulation_scope is not None:raise ValueError('Only simulated data may have simulation_scope')
 required(expectation,'expectation');required(observation,'observation');required(plan,'plan');local(root,plan)
 if not isinstance(artifacts,list) or not artifacts:raise ValueError('At least a log or artifact must be preserved')
 validate_metrics(metrics)
 if status=='completed' and (not metrics or not metrics_source):raise ValueError('Completed run needs metrics and a saved metrics source')
 if metrics:
  if not metrics_source or load_json(local(root,metrics_source))!=metrics:raise ValueError('Metrics differ from saved metrics file')
 if command is not None and (not isinstance(command,list) or not all(isinstance(x,str) for x in command)):raise ValueError('Command is an inert list, not an executable action')
 names=[plan,*artifacts]+([metrics_source] if metrics_source else [])
 with lock(root):
  s=load_state(root);record={'schema_version':1,'project_id':s['project_id'],'run_id':run_id,'created_at':now(),'data_kind':data_kind,'status':status,'plan':plan,'expectation':expectation,'observation':observation,'command':command or [],'metrics':metrics,'metrics_source':metrics_source,'artifacts':fingerprint(root,names),'simulation_scope':simulation_scope,'evidence_scope':('simulation_model_only' if simulation_scope=='scientific_model' else 'software_acceptance_only') if data_kind=='simulated' else 'source_scope_requires_review','review':'mechanical receipt; not scientific certification'}
  write_new(local(root,'runs/'+run_id+'.json',False),record)
 return record

def register_figure(root,figure_id,run_ids,asset,data,script,caption):
 identifier(figure_id);required(caption,'caption')
 if len({asset,data,script})!=3:raise ValueError('Figure asset, data and script must be distinct files')
 if not isinstance(run_ids,list) or not run_ids:raise ValueError('A result figure needs source runs')
 runs=[load_run(root,r) for r in run_ids]
 if any(r['status']!='completed' for r in runs):raise ValueError('Result figure requires completed runs')
 sources={a['path'] for r in runs for a in r['artifacts']}
 if data not in sources:raise ValueError('Figure data is not an artifact of its cited runs')
 with lock(root):
  s=load_state(root);record={'schema_version':1,'project_id':s['project_id'],'figure_id':figure_id,'run_ids':run_ids,'caption':caption,'data_kinds':sorted({r['data_kind'] for r in runs}),'artifacts':fingerprint(root,[asset,data,script]),'created_at':now()}
  write_new(local(root,'figures/'+figure_id+'.json',False),record)
 return record

def check_claim(root,record):
 if record['kind'] not in {'engineering_test','research_result','hypothesis'}:raise ValueError('Unknown claim kind')
 required(record['text'],'claim text');required(record['scope'],'scope')
 if record['kind']!='hypothesis' and not record['run_ids']:raise ValueError('A result claim requires evidence')
 runs=[load_run(root,r) for r in record['run_ids']]
 if any(r['status']!='completed' for r in runs):raise ValueError('Failed or interrupted runs cannot support a positive result claim')
 if record['kind']=='research_result' and any(r['data_kind']=='simulated' and r.get('simulation_scope','software_acceptance')!='scientific_model' for r in runs):raise ValueError('Software-acceptance simulation cannot support a real research-result claim')
 for f in record['figure_ids']:
  fig=load_json(local(root,'figures/'+identifier(f)+'.json'))
  if not set(fig['run_ids']).issubset(record['run_ids']):raise ValueError('Figure refers to runs outside this claim')

def register_claim(root,claim_id,text,run_ids,figure_ids,kind,scope,citations=None):
 identifier(claim_id)
 with lock(root):
  s=load_state(root);record={'schema_version':1,'project_id':s['project_id'],'claim_id':claim_id,'text':text,'kind':kind,'scope':scope,'run_ids':run_ids,'figure_ids':figure_ids,'citations':citations or [],'created_at':now(),'review':'links checked only; semantic support requires source reading'}
  try:check_claim(root,record)
  except FileNotFoundError as e:raise ValueError('Missing claim evidence: '+str(e)) from e
  write_new(local(root,'claims/'+claim_id+'.json',False),record)
 return record

def audit(root):
 state=load_state(root);errors=[];counts={x:0 for x in ['runs','figures','claims']}
 for folder in counts:
  for path in sorted(local(root,folder,False).glob('*.json')):
   counts[folder]+=1
   try:
    path=local(root,path.relative_to(root_path(root)).as_posix());d=load_json(path)
    if d.get('project_id')!=state['project_id']:raise ValueError('Project identity mismatch')
    record_id=d.get({'runs':'run_id','figures':'figure_id','claims':'claim_id'}[folder]);identifier(record_id)
    if path.stem!=record_id:raise ValueError('Record ID and filename differ')
    for a in d.get('artifacts',[]):
     p=local(root,a['path'])
     if p.stat().st_size!=a['bytes'] or digest(p)!=a['sha256']:raise ValueError('Changed artifact '+a['path'])
    if folder=='runs':
     if d.get('data_kind') not in DATA_KINDS or d.get('status') not in STATUSES:raise ValueError('Invalid run enum')
     validate_metrics(d['metrics']);required(d['expectation'],'expectation');required(d['observation'],'observation')
     if d['data_kind']=='simulated':
      scope=d.get('simulation_scope','software_acceptance')
      if scope not in {'software_acceptance','scientific_model'}:raise ValueError('Invalid simulation scope')
      expected_scope='simulation_model_only' if scope=='scientific_model' else 'software_acceptance_only'
      if d['evidence_scope']!=expected_scope:raise ValueError('Inconsistent simulation scope receipt')
     elif d.get('simulation_scope') is not None:raise ValueError('Unexpected simulation scope')
     if not d.get('artifacts'):raise ValueError('Run has no artifacts')
     paths={a['path'] for a in d['artifacts']}
     if d['plan'] not in paths:raise ValueError('Missing plan receipt')
     if d['status']=='completed' and (not d['metrics'] or not d['metrics_source']):raise ValueError('Completed run missing metrics')
     if d['metrics'] and (d['metrics_source'] not in paths or load_json(local(root,d['metrics_source']))!=d['metrics']):raise ValueError('Metrics are not bound to saved source')
    elif folder=='figures':
     if not d['run_ids'] or len(d.get('artifacts',[]))!=3:raise ValueError('Invalid result figure')
     runs=[load_run(root,r) for r in d['run_ids']]
     if any(r['status']!='completed' for r in runs):raise ValueError('Incomplete figure evidence')
     if d.get('data_kinds')!=sorted({r['data_kind'] for r in runs}):raise ValueError('Figure data kinds differ from source runs')
     if d['artifacts'][1]['path'] not in {a['path'] for r in runs for a in r['artifacts']}:raise ValueError('Unrelated figure data')
    else:check_claim(root,d)
   except (ValueError,KeyError,TypeError,FileNotFoundError,json.JSONDecodeError) as e:errors.append(path.name+': '+str(e))
 return {'ok':not errors,'project_id':state['project_id'],'counts':counts,'errors':errors,'limits':['Mechanical consistency only, not novelty, causal inference or semantic certification.','Receipts are not tamper-proof signatures; maintain backups and version control.','Simulation evidence is software acceptance or model-scoped research, never automatic proof of real-device or population effects.']}

def main():
 if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf8')
 if hasattr(sys.stderr,'reconfigure'):sys.stderr.reconfigure(encoding='utf8')
 parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest='cmd',required=True)
 p=sub.add_parser('init');p.add_argument('root');p.add_argument('--title',required=True);p.add_argument('--domain',default='general')
 for name in ['status','audit']:
  p=sub.add_parser(name);p.add_argument('root')
 p=sub.add_parser('focus');p.add_argument('root');p.add_argument('--question',required=True);p.add_argument('--stage',required=True);p.add_argument('--decision',required=True)
 for name in ['register-run','register-figure','register-claim']:
  p=sub.add_parser(name);p.add_argument('root');p.add_argument('--record',required=True,help='JSON input; must be local, no execution')
 args=vars(parser.parse_args());cmd=args.pop('cmd');root=args.pop('root')
 try:
  if cmd=='init':result=init_project(root,**args)
  elif cmd=='status':result=load_state(root)
  elif cmd=='audit':result=audit(root)
  elif cmd=='focus':result=update_focus(root,**args)
  else:
   body=load_json(args['record']);result={'register-run':register_run,'register-figure':register_figure,'register-claim':register_claim}[cmd](root,**body)
  print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False));return 1 if cmd=='audit' and not result['ok'] else 0
 except (ValueError,FileNotFoundError,FileExistsError,TypeError,KeyError) as e:print(json.dumps({'error':str(e)},ensure_ascii=False),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
