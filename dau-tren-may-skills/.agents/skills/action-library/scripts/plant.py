"""Planar R6 foot planting for a rigid stance. Feed the raw world-space sole BEFORE correction each frame."""
class FootLock:
    def __init__(self):
        self.contact=None
        self.xy=(0.,0.)
    def step(self,foot,sole=None,release=.2):
        if foot is None:
            self.contact=None
            self.xy=tuple(v*(1-max(0,min(1,release))) for v in self.xy)
        else:
            if foot!=self.contact:
                self.anchor=tuple(sole[i]+self.xy[i] for i in range(2))
                self.contact=foot
            self.xy=tuple(self.anchor[i]-sole[i] for i in range(2))
        return (*self.xy,0.)
if __name__=='__main__':
    from math import dist
    lock=FootLock()
    for j in range(12):
        sole=(1+j*.011,-j*.005,0.)
        delta=lock.step('left',sole)
        assert dist((1,0,0),[x+y for x,y in zip(sole,delta)])<1e-6
    assert lock.step(None,release=1)==(0,0,0)
    print('OK')
