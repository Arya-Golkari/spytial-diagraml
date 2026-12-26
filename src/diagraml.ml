module rec Value : sig
  type t

  val compare : t -> t -> int

  val int : int -> t
  val float : float -> t
  val bool : bool -> t
  val string : string -> t

end = struct
  type t = 
  | Int of string
  | Float of string
  | Bool of string
  | String of string
  | Char of string
  | Unit of string
  | Variant of variant
  | List of t list
  (* | Set of t list *)
  and variant = {
    obj : Obj.t;
    types : string list;
    label : string;
    fields : (string * t Lazy.t) list
  }

  let compare (t1 : t) (t2 : t) =
    let hash1 = Hashtbl.hash t1 in
    let hash2 = Hashtbl.hash t2 in
    Int.compare hash1 hash2

  let int x = Int (string_of_int x)
  let float x = Float (string_of_float x)
  let bool x = Bool (string_of_bool x)
  let string x = String x
  let char x = Char (String.make 1 x)
  let unit () = Unit "unit"
  
  let variant obj ~types ~label ~fields = 
    Variant {obj=Obj.repr obj; types; label; fields}
  
  let field name converter x = (name, lazy (converter x))

  let list converter xs = List (List.map converter xs)
  (* let set converter xs = Set (List.map converter xs) *)
end