import * as T from "three";
import {traveller} from "../scenery.js";
import {scale} from "./district.mjs";
export function referenceWalker(color){
  const person=traveller(T,color),box=new T.Box3().setFromObject(person);
  const height=scale.referenceHeight/(box.max.y-box.min.y);
  const width=.72/(box.max.x-box.min.x);
  person.scale.set(width,height,width);
  person.position.y-=box.min.y*height;
  return person;
}
