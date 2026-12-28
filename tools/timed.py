# makes model-t.onnx: the speech model, also reporting how long every sound lasts (needs: pip install onnx)
import onnx;from onnx import helper,TensorProto
R='/home/user/reader/model/';m=onnx.load(R+'model.onnx');g=m.graph
g.node.append(helper.make_node('Cast',['/encoder/Clip_output_0'],['duration'],to=TensorProto.INT64))
g.output.append(helper.make_tensor_value_info('duration',TensorProto.INT64,None));onnx.save(m,R+'model-t.onnx')
