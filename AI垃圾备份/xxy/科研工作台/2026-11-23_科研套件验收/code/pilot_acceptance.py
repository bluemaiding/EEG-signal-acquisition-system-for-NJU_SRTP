"""Deterministic software-acceptance probes. No hardware, humans, APIs or novelty claims."""
from __future__ import annotations
import argparse,binascii,csv,json,struct,sys
from pathlib import Path
import numpy as np

def crc(raw):return binascii.crc_hqx(raw,0xffff)
def smooth(x,alpha):
 if not 0<alpha<=1:raise ValueError('alpha must be in (0, 1]')
 x=np.asarray(x,dtype=float);y=x.copy()
 for i in range(1,len(y)):y[i]=alpha*x[i]+(1-alpha)*y[i-1]
 return y

def trajectory_data(seed,n,noise):
 rng=np.random.default_rng(seed);t=np.arange(n)/60
 truth=np.column_stack([.5+.22*np.sin(2*np.pi*.2*t)+.04*np.sin(2*np.pi*.7*t),.5+.18*np.cos(2*np.pi*.15*t)])
 return np.column_stack([t,truth,truth+rng.normal(0,noise,truth.shape)])

def lag_samples(truth,estimate,max_lag):
 truth=np.asarray(truth);estimate=np.asarray(estimate)
 if np.std(truth)<1e-12 or np.std(estimate)<1e-12:return 0
 # Minimize aligned squared error on a fixed window for all causal lag candidates.
 if len(truth)<=2*max_lag:raise ValueError('signal too short for lag window')
 scores=[np.mean((estimate[max_lag:-max_lag]-truth[max_lag-k:len(truth)-max_lag-k])**2) for k in range(max_lag+1)]
 return int(np.argmin(scores))

def frame(seq,values):
 if len(values)!=8:raise ValueError('exactly eight channels required')
 payload=struct.pack('<I8i',seq,*values);body=struct.pack('<H',len(payload))+payload
 return b'\xa5\x5a'+body+struct.pack('<H',crc(body))
class Parser:
 def __init__(self):self.buffer=bytearray();self.crc_errors=0;self.discarded_bytes=0
 def feed(self,chunk):
  self.buffer.extend(chunk);out=[]
  while len(self.buffer)>=2:
   i=self.buffer.find(b'\xa5\x5a')
   if i<0:
    keep=1 if self.buffer[-1]==0xa5 else 0;self.discarded_bytes+=len(self.buffer)-keep
    self.buffer[:]=self.buffer[-1:] if keep else b'';break
   if i:self.discarded_bytes+=i;del self.buffer[:i]
   if len(self.buffer)<4:break
   length=struct.unpack_from('<H',self.buffer,2)[0]
   if length!=36:self.discarded_bytes+=1;del self.buffer[0];continue
   total=length+6
   if len(self.buffer)<total:break
   if crc(self.buffer[2:total-2])!=struct.unpack_from('<H',self.buffer,total-2)[0]:
    self.crc_errors+=1;self.discarded_bytes+=1;del self.buffer[0];continue
   seq,*values=struct.unpack('<I8i',self.buffer[4:total-2]);out.append((seq,values));del self.buffer[:total]
  return out

def peak_hz(x,fs):
 x=np.asarray(x,dtype=float);spec=np.abs(np.fft.rfft((x-x.mean())*np.hanning(len(x))));freq=np.fft.rfftfreq(len(x),1/fs);return float(freq[1+np.argmax(spec[1:])])
def write_csv(path,header,rows):
 with path.open('w',encoding='utf8',newline='') as f:w=csv.writer(f);w.writerow(header);w.writerows(rows)
def plots():
 import matplotlib
 matplotlib.use('Agg');import matplotlib.pyplot as plt
 plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none'})
 return plt

def trajectory(config,out):
 plt=plots();noise=config['noise'];alphas=config['alphas'];allrows=[];stats=[]
 for seed in config['seeds']:
  a=trajectory_data(seed,config['n'],noise);truth=a[:,1:3];raw=a[:,3:5]
  for alpha in alphas:
   y=smooth(raw,alpha);rmse=float(np.sqrt(np.mean(np.sum((y[20:]-truth[20:])**2,axis=1))));lag=lag_samples(truth[20:,0],y[20:,0],20)
   stats.append([seed,alpha,rmse,lag,lag*1000/60]);allrows.extend([[seed,alpha,*a[i],*y[i]] for i in range(len(a))])
 write_csv(out/'trajectory.csv',['seed','alpha','time_s','truth_x','truth_y','raw_x','raw_y','filtered_x','filtered_y'],allrows)
 write_csv(out/'per_seed.csv',['seed','alpha','rmse_norm','lag_samples','lag_ms'],stats)
 baseline=np.array([r[2] for r in stats if r[1]==1]);chosen=np.array([r[2] for r in stats if r[1]==.25]);lags=np.array([r[4] for r in stats if r[1]==.25]);diff=chosen-baseline
 metrics={'raw_rmse_mean':{'value':float(baseline.mean()),'unit':'normalized_coordinate'},'alpha025_rmse_mean':{'value':float(chosen.mean()),'unit':'normalized_coordinate'},'paired_rmse_delta_mean':{'value':float(diff.mean()),'unit':'normalized_coordinate'},'paired_delta_sd_across_synthetic_seeds':{'value':float(diff.std(ddof=1)),'unit':'normalized_coordinate'},'alpha025_lag_mean':{'value':float(lags.mean()),'unit':'ms'},'synthetic_replicates':{'value':len(baseline),'unit':'seeds'}}
 a=trajectory_data(config['seeds'][0],config['n'],noise);fig,ax=plt.subplots(1,2,figsize=(11,3.6),layout='constrained')
 ax[0].plot(a[:180,0],a[:180,3],alpha=.4,lw=.8,label='Noisy input');ax[0].plot(a[:180,0],a[:180,1],color='black',lw=1.6,label='Truth');ax[0].plot(a[:180,0],smooth(a[:,3],.25)[:180],color='#0072B2',label='Causal EMA, alpha=.25');ax[0].set(xlabel='Time (s)',ylabel='x (normalized coordinate)',title='Synthetic trajectory, seed=0');ax[0].legend(fontsize=8)
 for alpha,color in zip(alphas,['#777777','#E69F00','#0072B2']):
  sub=np.array([r for r in stats if r[1]==alpha]);ax[1].scatter(sub[:,4],sub[:,2],s=22,alpha=.7,label=f'alpha={alpha}',color=color)
 ax[1].set(xlabel='Estimated causal lag (ms)',ylabel='2D RMSE (normalized coordinate)',title='Each point = one synthetic seed');ax[1].legend(fontsize=8);fig.suptitle('SOFTWARE ACCEPTANCE ONLY - no X5 / camera / user measurements',fontsize=11)
 fig.savefig(out/'trajectory.png',dpi=180);fig.savefig(out/'trajectory.svg');plt.close(fig)
 assert metrics['alpha025_rmse_mean']['value']<metrics['raw_rmse_mean']['value'],'Preset software expectation not met'
 assert metrics['alpha025_lag_mean']['value']>0,'Causal lag should be positive'
 return metrics

def decode(stream):
 parser=Parser();out=[];pos=0;sizes=[1,3,17,64,5,233];i=0
 while pos<len(stream):n=sizes[i%len(sizes)];out+=parser.feed(stream[pos:pos+n]);pos+=n;i+=1
 return parser,out

def eeg(config,out):
 plt=plots();n=config['n'];fs=config['fs'];freqs=config['frequencies'];t=np.arange(n)/fs
 values=np.rint(100000*np.sin(2*np.pi*t[:,None]*np.array(freqs))).astype(np.int32)
 frames=[frame(i,[int(v) for v in values[i]]) for i in range(n)];clean=b''.join(frames);bad=[]
 for i,f in enumerate(frames):
  if i in config['dropped']:continue
  if i in config['corrupted']:f=bytearray(f);f[13]^=0x40;f=bytes(f)
  bad.append(f)
 damaged=b'noise'+b''.join(bad);(out/'clean_stream.bin').write_bytes(clean);(out/'damaged_stream.bin').write_bytes(damaged)
 parser,c=decode(clean);broken,d=decode(damaged);seq=[r[0] for r in d];missing=sorted(set(range(n))-set(seq));expected=sorted(config['dropped']+config['corrupted']);gaps=sum(max(0,b-a-1) for a,b in zip(seq,seq[1:]))
 assert len(c)==n and all(v==[int(k) for k in values[i]] for i,v in c),'clean parsing mismatch'
 assert missing==expected and gaps==len(expected),'damage recovery mismatch'
 assert broken.crc_errors==len(config['corrupted']),'CRC detection mismatch'
 peaks=[peak_hz(values[:,i],fs) for i in range(8)];max_error=max(abs(a-b) for a,b in zip(peaks,freqs));assert max_error<=fs/n,'spectral peak mismatch'
 write_csv(out/'signals.csv',['sequence','time_s']+[f'ch{i+1}_count' for i in range(8)],[[i,t[i],*values[i]] for i in range(n)])
 write_csv(out/'parsed_damaged.csv',['sequence']+[f'ch{i+1}_count' for i in range(8)],[[i,*v] for i,v in d])
 write_csv(out/'frequency_peaks.csv',['channel','expected_hz','observed_hz'],[[i+1,freqs[i],peaks[i]] for i in range(8)])
 (out/'fault_manifest.json').write_text(json.dumps({'dropped':config['dropped'],'corrupted':config['corrupted'],'observed_missing':missing,'crc_errors':broken.crc_errors,'note':'known injected faults, not estimated real link BER'},indent=2),encoding='utf8')
 fig,ax=plt.subplots(1,3,figsize=(12,3.4),layout='constrained')
 for ch in range(3):ax[0].plot(t[:250],values[:250,ch]/100000+ch*2.5,lw=.9,label=f'ch{ch+1}: {freqs[ch]} Hz')
 ax[0].set(xlabel='Time (s)',ylabel='Amplitude / 100000 + offset',title='3 of 8 synthetic channels');ax[0].legend(fontsize=8)
 spec=np.abs(np.fft.rfft((values[:,0]-values[:,0].mean())*np.hanning(n)));ax[1].plot(np.fft.rfftfreq(n,1/fs),spec/spec.max(),color='#0072B2');ax[1].set(xlim=(0,40),xlabel='Frequency (Hz)',ylabel='Relative magnitude',title=f'Clean ch1; Hann; df={fs/n:g} Hz')
 ax[2].step(seq[1:],[b-a-1 for a,b in zip(seq,seq[1:])],where='mid',color='#D55E00');ax[2].set(xlabel='Received sequence',ylabel='Missing since previous frame',title='Known damage: drop 2, corrupt 2');fig.suptitle('SIMULATED DIGITAL CHAIN ONLY - no AFE / MCU / human acquisition',fontsize=11)
 fig.savefig(out/'eeg.png',dpi=180);fig.savefig(out/'eeg.svg');plt.close(fig)
 return {'clean_frames':{'value':len(c),'unit':'frames'},'damaged_valid_frames':{'value':len(d),'unit':'frames'},'missing_sequence_count':{'value':gaps,'unit':'frames'},'crc_errors':{'value':broken.crc_errors,'unit':'frames'},'max_frequency_error':{'value':max_error,'unit':'Hz'},'frame_bytes':{'value':len(frames[0]),'unit':'bytes'},'payload_wire_rate_8N1':{'value':len(frames[0])*fs*10,'unit':'bit/s'}}

def main():
 if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf8')
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('kind',choices=['trajectory','eeg']);ap.add_argument('--config',required=True);ap.add_argument('--out',required=True);ap.add_argument('--negative-control',action='store_true');a=ap.parse_args()
 config=json.loads(Path(a.config).read_text(encoding='utf8'));out=Path(a.out);out.mkdir(parents=True,exist_ok=False)
 print('SOFTWARE ACCEPTANCE ONLY; data_kind=simulated',flush=True);print('config='+json.dumps(config,sort_keys=True),flush=True)
 if a.negative_control:raise RuntimeError('Intentional failed-run retention test; not a scientific experiment failure')
 metrics={'trajectory':trajectory,'eeg':eeg}[a.kind](config,out);(out/'metrics.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf8');print(json.dumps(metrics,indent=2),flush=True);print('Preset software assertions passed; not research validation',flush=True)
if __name__=='__main__':main()
